"""Goldfragen messen: grep gegen RAG, ohne Sprachmodell, 0 EUR.

Liest rag/goldfragen.md, eine Tabelle:
  | ID | Frage | Soll-Quelle | Kernaussage |
  | G1 | Wie starte ich nur die Integrationstests? | docs/testing.md | ./gradlew integrationTest |
Soll-Quelle ist ein Pfad relativ zum Repo. "keine" heißt: Die Antwort steht nirgends.

Für jede Frage: Auf welchem Platz steht die Soll-Quelle?
  grep     = wie grep: Dateien nach Zahl der gefundenen Wörter aus der Frage sortiert
  Vektor   = nur Vektorsuche
  +Rerank  = Vektorsuche, dann Re-Ranker
Treffer = Soll-Quelle unter den ersten 3 Dateien.

Start:   .venv/bin/python rag/messen.py
"""
from __future__ import annotations

import json
import re
import sys

from einstellungen import CHUNK_GROESSE, EMBED_MODELL, GOLD, STUECKE
from suche import suche

STOPP = set(
    "a an the in of to and or for from with how do i is it at by on into what my can be does this that are we you"
    " which when where why should our use used"
    " ich wie ein eine einen einem der die das des und oder zu im in den dem mit was kann wird werden ist sind"
    " wir mir mich man bei für fuer auf aus nach von vom zum zur welche welcher welches wann wo warum soll muss"
    " gibt es nicht kein keine nur auch noch schon".split())


def goldfragen() -> list[dict]:
    if not GOLD.exists():
        sys.exit("rag/goldfragen.md fehlt. Tabelle: | ID | Frage | Soll-Quelle | Kernaussage |")
    fragen = []
    for z in GOLD.read_text(encoding="utf-8").splitlines():
        if not re.match(r"\|\s*G\d", z):
            continue
        teile = [t.strip().strip("`") for t in z.strip().strip("|").split("|")]
        if len(teile) >= 3:
            fragen.append({"id": teile[0], "frage": teile[1], "soll": teile[2].split(":")[0],
                           "kern": teile[3] if len(teile) > 3 else ""})
    if not fragen:
        sys.exit("Keine Zeile mit | G1 | ... in rag/goldfragen.md gefunden.")
    return fragen


def grep_rang(frage: str, soll: str, dateien: dict[str, str]) -> int | None:
    woerter = {w for w in re.findall(r"[\w.-]+", frage.lower()) if w not in STOPP and len(w) > 2}
    punkte = sorted(((sum(1 for w in woerter if w in text), quelle) for quelle, text in dateien.items()),
                    key=lambda p: -p[0])
    for rang, (n, quelle) in enumerate(punkte, 1):
        if quelle == soll:
            return rang if n > 0 else None
    return None


def rang_in(treffer: list[dict], soll: str) -> int | None:
    dateien = []
    for t in treffer:
        if t["quelle"] not in dateien:
            dateien.append(t["quelle"])
    return dateien.index(soll) + 1 if soll in dateien else None


def zelle(rang: int | None) -> str:
    return "  -  " if rang is None else f"{rang:>2} {'ok' if rang <= 3 else '  '}"


def main() -> None:
    fragen = goldfragen()
    dateien: dict[str, str] = {}
    for z in STUECKE.read_text(encoding="utf-8").splitlines():
        s = json.loads(z)
        dateien[s["quelle"]] = dateien.get(s["quelle"], "") + "\n" + s["text"].lower()
    print(f"Modell {EMBED_MODELL}, CHUNK_GROESSE={CHUNK_GROESSE}, {len(dateien)} Dateien im Index")
    print(f"{'ID':<4} {'grep':>6} {'Vektor':>7} {'+Rerank':>8}   bester Treffer (+Rerank, Wert)")
    zahl = {"grep": 0, "vek": 0, "rr": 0}
    for f in fragen:
        vek = suche(f["frage"], k=20, rerank=False)
        rr = suche(f["frage"], k=20, rerank=True)
        bester = f"{rr[0]['quelle']}:{rr[0]['zeile']} ({rr[0]['rerank_score']:.1f})"
        if f["soll"].lower() == "keine":
            print(f"{f['id']:<4} {'keine Soll-Quelle':>23}   {bester}  <- Wert stark negativ? Dann gut.")
            continue
        if f["soll"] not in dateien:
            print(f"{f['id']:<4} Soll-Quelle {f['soll']} ist nicht im Index. Pfad oder rag/quellen.txt prüfen.")
            continue
        r = {"grep": grep_rang(f["frage"], f["soll"], dateien), "vek": rang_in(vek, f["soll"]),
             "rr": rang_in(rr, f["soll"])}
        for name, rang in r.items():
            zahl[name] += 1 if rang is not None and rang <= 3 else 0
        print(f"{f['id']:<4} {zelle(r['grep']):>6} {zelle(r['vek']):>7} {zelle(r['rr']):>8}   {bester}")
    n = sum(1 for f in fragen if f["soll"].lower() != "keine" and f["soll"] in dateien)
    print(f"\nTreffer in den Top 3 (von {n}): grep {zahl['grep']}, Vektor {zahl['vek']}, +Rerank {zahl['rr']}")
    print("Zahl = Platz der Soll-Quelle unter den Dateien, '-' = nicht gefunden. "
          "Re-Ranker-Wert: über 0 passt, stark negativ passt nicht.")


if __name__ == "__main__":
    main()
