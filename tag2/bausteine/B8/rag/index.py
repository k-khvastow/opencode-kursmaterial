"""Index bauen: Dateien sammeln, aufbereiten, in Stücke schneiden, einbetten.

Was hinein kommt, steht in rag/quellen.txt (ein Muster pro Zeile, relativ zum Repo):
  docs/**/*.md        alle Markdown-Dateien unter docs/
  README.md           eine Datei
  !docs/intern/**     ausschließen (Zeile beginnt mit !)
  # Kommentar
Nie im Index, egal was in quellen.txt steht: .git, .venv, node_modules, rag/daten, Build-Ordner,
.env*, Schlüsseldateien, Binärdateien, Dateien über 500 KB.

Markdown wird an Überschriften geschnitten, alles andere in Blöcke von 40 Zeilen.
Jedes Stück behält Datei, Zeile und Abschnitt: daraus wird später die Quelle.

Start:   .venv/bin/python rag/index.py             baut den Index
         .venv/bin/python rag/index.py --liste     zeigt nur, welche Dateien hinein kämen
         .venv/bin/python rag/index.py --pruefen   lädt nur die Modelle
"""
from __future__ import annotations

import fnmatch
import json
import re
import sys
import time
from pathlib import Path

from einstellungen import (CHUNK_GROESSE, DATEN, EMBED_MODELL, INFO, QUELLEN, RERANK_MODELL, ROOT, STUECKE,
                           VEKTOREN, einbetter, reranker)

NIE_ORDNER = {".git", ".venv", "venv", "node_modules", "target", "build", "dist", "__pycache__", ".idea",
              ".gradle", ".mvn", ".next", ".tox", ".pytest_cache"}
NIE_DATEI = [".env", ".env.*", "*.pem", "*.key", "*.p12", "*.pfx", "id_rsa*", "id_ed25519*", "*secret*",
             "*credential*", "*.lock", "package-lock.json"]
MAX_BYTES = 500_000
BLOCK_ZEILEN = 40
MARKDOWN = {".md", ".markdown", ".mdx"}


def muster_lesen() -> tuple[list[str], list[str]]:
    if not QUELLEN.exists():
        sys.exit("rag/quellen.txt fehlt. Lege sie an, z. B. mit einer Zeile: docs/**/*.md")
    rein, raus = [], []
    for zeile in QUELLEN.read_text(encoding="utf-8").splitlines():
        zeile = zeile.strip()
        if not zeile or zeile.startswith("#"):
            continue
        (raus if zeile.startswith("!") else rein).append(zeile.lstrip("!").strip())
    return rein, raus


def dateien_sammeln() -> tuple[list[Path], list[str]]:
    rein, raus = muster_lesen()
    gefunden, uebersprungen = {}, []
    for muster in rein:
        for pfad in sorted(ROOT.glob(muster)):
            if not pfad.is_file():
                continue
            rel = pfad.relative_to(ROOT).as_posix()
            teile = set(pfad.relative_to(ROOT).parts[:-1])
            if teile & NIE_ORDNER or rel.startswith("rag/"):
                continue
            if any(fnmatch.fnmatch(pfad.name.lower(), m) for m in NIE_DATEI):
                uebersprungen.append(f"{rel} (gesperrt)")
                continue
            if any(fnmatch.fnmatch(rel, m) for m in raus):
                continue
            if pfad.stat().st_size > MAX_BYTES:
                uebersprungen.append(f"{rel} (über 500 KB)")
                continue
            if b"\0" in pfad.read_bytes()[:4096]:
                uebersprungen.append(f"{rel} (binär)")
                continue
            gefunden[rel] = pfad
    return [gefunden[k] for k in sorted(gefunden)], uebersprungen


def woerter_teilen(zeilen: list[tuple[int, str]], groesse: int) -> list[list[tuple[int, str]]]:
    """Teilt einen langen Abschnitt zeilenweise, sodass jedes Teil höchstens etwa groesse Wörter hat."""
    teile, aktuell, n = [], [], 0
    for nr, z in zeilen:
        w = len(z.split())
        if aktuell and n + w > groesse:
            teile.append(aktuell)
            aktuell, n = [], 0
        aktuell.append((nr, z))
        n += w
    if aktuell:
        teile.append(aktuell)
    return teile


def markdown_stuecke(text: str) -> tuple[str, list[tuple[str, list[tuple[int, str]]]]]:
    """[(abschnitt, [(zeilennummer, zeile)])], geschnitten an #, ##, ### außerhalb von Code-Blöcken."""
    titel, abschnitt, puffer, teile, im_code = "", "Anfang", [], [], False
    zeilen = text.splitlines()
    ende_kopf = 0
    if zeilen and zeilen[0].strip() == "---":  # YAML-Kopf (Front Matter) ist Metadaten, kein Inhalt
        ende_kopf = next((i + 1 for i, z in enumerate(zeilen[1:], 1) if z.strip() == "---"), 0)
    for nr, zeile in enumerate(zeilen, 1):
        if nr <= ende_kopf:
            continue
        if zeile.lstrip().startswith("```"):
            im_code = not im_code
        treffer = None if im_code else re.match(r"^(#{1,3})\s+(.*)", zeile)
        if treffer:
            if any(z.strip() for _, z in puffer):
                teile.append((abschnitt, puffer))
            abschnitt, puffer = treffer.group(2).strip(), [(nr, zeile)]
            if treffer.group(1) == "#" and not titel:
                titel = abschnitt
        else:
            puffer.append((nr, zeile))
    if any(z.strip() for _, z in puffer):
        teile.append((abschnitt, puffer))
    return titel, teile


def block_stuecke(text: str) -> list[tuple[str, list[tuple[int, str]]]]:
    zeilen = list(enumerate(text.splitlines(), 1))
    teile = []
    for i in range(0, len(zeilen), BLOCK_ZEILEN):
        block = zeilen[i:i + BLOCK_ZEILEN]
        if any(z.strip() for _, z in block):
            teile.append((f"Zeilen {block[0][0]}-{block[-1][0]}", block))
    return teile


def stuecke_bauen(dateien: list[Path]) -> list[dict]:
    stuecke = []
    for pfad in dateien:
        rel = pfad.relative_to(ROOT).as_posix()
        text = pfad.read_text(encoding="utf-8", errors="replace")
        if pfad.suffix.lower() in MARKDOWN:
            titel, abschnitte = markdown_stuecke(text)
        else:
            titel, abschnitte = "", block_stuecke(text)
        for abschnitt, zeilen in abschnitte:
            for teil in woerter_teilen(zeilen, CHUNK_GROESSE):
                inhalt = "\n".join(z for _, z in teil).strip()
                if not inhalt:
                    continue
                stuecke.append({"quelle": rel, "zeile": teil[0][0], "bis": teil[-1][0], "titel": titel or rel,
                                "abschnitt": abschnitt, "text": inhalt})
    return stuecke


def main() -> None:
    if "--pruefen" in sys.argv:
        einbetter(); reranker()
        print(f"Modelle bereit: {EMBED_MODELL}, {RERANK_MODELL}")
        return
    dateien, uebersprungen = dateien_sammeln()
    if "--liste" in sys.argv:
        for d in dateien:
            print(d.relative_to(ROOT).as_posix())
        for u in uebersprungen:
            print(f"übersprungen: {u}")
        print(f"\n{len(dateien)} Dateien, {sum(d.stat().st_size for d in dateien) // 1024} KB")
        return
    if not dateien:
        sys.exit("Keine Datei gefunden. Muster in rag/quellen.txt prüfen: .venv/bin/python rag/index.py --liste")
    start = time.time()
    stuecke = stuecke_bauen(dateien)
    # Eingebettet wird Datei + Abschnitt + Text: so trägt jedes Stück seinen Zusammenhang mit.
    eingaben = [f"{s['titel']} > {s['abschnitt']}\n{s['text']}" for s in stuecke]
    import numpy as np
    vektoren = np.array(list(einbetter().embed(eingaben)), dtype=np.float32)
    vektoren /= np.linalg.norm(vektoren, axis=1, keepdims=True)
    DATEN.mkdir(exist_ok=True)
    np.save(VEKTOREN, vektoren)
    with STUECKE.open("w", encoding="utf-8") as aus:
        for s in stuecke:
            aus.write(json.dumps(s, ensure_ascii=False) + "\n")
    INFO.write_text(json.dumps({"modell": EMBED_MODELL, "dateien": len(dateien), "stuecke": len(stuecke),
                                "chunk_groesse": CHUNK_GROESSE, "gebaut": time.strftime("%Y-%m-%d %H:%M")},
                               ensure_ascii=False), encoding="utf-8")
    for u in uebersprungen:
        print(f"übersprungen: {u}")
    print(f"{len(dateien)} Dateien, {len(stuecke)} Stücke (CHUNK_GROESSE={CHUNK_GROESSE}), "
          f"Vektoren {vektoren.shape[0]} x {vektoren.shape[1]}, {time.time() - start:.1f} s, Modell {EMBED_MODELL}")
    print("Ergebnis: rag/daten/stuecke.jsonl, rag/daten/vektoren.npy")


if __name__ == "__main__":
    main()
