# rag/: lokales RAG für die Doku in diesem Repo (Block 8)

Alles läuft auf deiner CPU. Nichts verlässt den Rechner, bis ein Agent Treffer in den Chat holt.

| Datei | Wozu |
|---|---|
| `quellen.txt` | was in den Index kommt (Muster, `!` schließt aus) |
| `index.py` | Index bauen, `--liste` zeigt nur die Dateien |
| `suche.py` | eine Frage von Hand stellen |
| `goldfragen.md` | fünf Fragen mit Soll-Quelle |
| `messen.py` | grep gegen Vektor gegen Re-Ranker auf den Goldfragen |
| `server.py` | MCP-Server `doku` mit `suche` und `lesen` |
| `vorlage_doku-rechercheur.md` | Subagent, der nur diese zwei Tools hat |
| `daten/` | der Index, nicht committen |

Einmal: `python3 -m venv .venv`, dann `.venv/bin/pip install -r rag/requirements.txt` (Windows: `.venv\Scripts\pip`).
Dann: `.venv/bin/python rag/index.py`, `.venv/bin/python rag/messen.py`.
Anmelden in OpenCode: `opencode mcp add doku -- .venv/bin/python rag/server.py`.
Knöpfe: `RERANK=0`, `K=3`, `CHUNK_GROESSE=80`, `RAG_MODELL=sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` (für deutsche Doku, danach Index neu bauen).
