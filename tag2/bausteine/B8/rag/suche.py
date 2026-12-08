"""Suchen und neu sortieren.

Vektorsuche = Frage einbetten, Ähnlichkeit zu allen Stücken (eine Matrixmultiplikation),
die besten KANDIDATEN nehmen. Re-Ranker = ein zweites Modell liest Frage und Stück zusammen
und vergibt einen genaueren Wert. Langsamer, darum nur auf den Kandidaten.

Start:   .venv/bin/python rag/suche.py "wie starte ich die Tests"
         .venv/bin/python rag/suche.py --vektor "wie starte ich die Tests"   (zeigt den Vektor)
Knöpfe:  RERANK=0, K=3
"""
from __future__ import annotations

import json
import sys

from einstellungen import EMBED_MODELL, INFO, K, KANDIDATEN, RERANK, STUECKE, VEKTOREN, einbetter, reranker

_stuecke = None
_vektoren = None
_stand = None


def laden():
    """Lädt den Index; ein neu gebauter Index wird beim nächsten Aufruf erkannt (kein Neustart nötig)."""
    global _stuecke, _vektoren, _stand
    import numpy as np
    if not VEKTOREN.exists():
        raise FileNotFoundError("Kein Index. Erst: .venv/bin/python rag/index.py")
    stand = VEKTOREN.stat().st_mtime
    if _stuecke is None or stand != _stand:
        info = json.loads(INFO.read_text(encoding="utf-8")) if INFO.exists() else {}
        if info.get("modell", EMBED_MODELL) != EMBED_MODELL:
            raise RuntimeError(f"Index wurde mit {info['modell']} gebaut, gesucht wird mit {EMBED_MODELL}. "
                               "Gleiches RAG_MODELL setzen oder Index neu bauen.")
        _stuecke = [json.loads(z) for z in STUECKE.read_text(encoding="utf-8").splitlines()]
        _vektoren = np.load(VEKTOREN)
        _stand = stand
    return _stuecke, _vektoren


def frage_vektor(frage: str):
    import numpy as np
    v = np.array(list(einbetter().query_embed([frage]))[0], dtype=np.float32)
    return v / np.linalg.norm(v)


def vektorsuche(frage: str, n: int = KANDIDATEN) -> list[dict]:
    import numpy as np
    stuecke, vektoren = laden()
    aehnlich = vektoren @ frage_vektor(frage)  # Kosinus, weil alle Vektoren Länge 1 haben
    beste = np.argsort(-aehnlich)[:n]
    return [{**stuecke[i], "vektor_score": float(aehnlich[i]), "vektor_rang": r + 1} for r, i in enumerate(beste)]


def suche(frage: str, k: int = K, rerank: bool = RERANK) -> list[dict]:
    kandidaten = vektorsuche(frage)
    if rerank:
        texte = [f"{s['titel']} > {s['abschnitt']}\n{s['text']}" for s in kandidaten]
        for s, w in zip(kandidaten, reranker().rerank(frage, texte)):
            s["rerank_score"] = float(w)
        kandidaten.sort(key=lambda s: -s["rerank_score"])
    return kandidaten[:k]


def main() -> None:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        sys.exit('Aufruf: .venv/bin/python rag/suche.py "deine Frage"')
    frage = " ".join(args)
    if "--vektor" in sys.argv:
        v = frage_vektor(frage)
        print(f"Vektor für '{frage}': {len(v)} Zahlen, Anfang {[round(float(x), 3) for x in v[:8]]} ...")
        return
    print(f"Frage: {frage}   (Re-Ranker {'an' if RERANK else 'aus'})\n")
    print(f"{'Rang':>4} {'vorher':>6}  {'Score':>6}  Quelle > Abschnitt")
    for r, s in enumerate(suche(frage), 1):
        score = s.get("rerank_score", s["vektor_score"])
        print(f"{r:>4} {s['vektor_rang']:>6}  {score:>6.2f}  {s['quelle']}:{s['zeile']} > {s['abschnitt']}")


if __name__ == "__main__":
    main()
