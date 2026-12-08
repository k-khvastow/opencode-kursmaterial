"""RAG-Baukasten (Block 8): gemeinsame Einstellungen. Alles lokal auf der CPU, kein Cloud-Dienst.

Der Ordner rag/ liegt in deinem Repo. Was in den Index kommt, steht in rag/quellen.txt.
Der Index liegt in rag/daten/ (nicht committen, steht in .gitignore).

Knöpfe (Umgebungsvariablen):
  CHUNK_GROESSE   Wörter je Stück (Standard 150)
  RERANK          1 = Re-Ranker an (Standard), 0 = aus
  K               Treffer, die zurückkommen (Standard 5)
  RAG_MODELL      Einbettungsmodell. Standard BAAI/bge-small-en-v1.5 (Englisch, 65 MB).
                  Für deutsche Doku: sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 (220 MB,
                  wird beim ersten Mal geladen). Nur beim Bauen setzen: Der Index merkt sich sein Modell
                  in rag/daten/info.json, Suche und Server nehmen es von dort.
                  Der Re-Ranker ist englisch: bei deutscher Doku mit RERANK=0 gegenmessen.
Geprüft: fastembed 0.7.4, mcp 2.3.0, Python 3.11, 07.12.2026.
"""
from __future__ import annotations

import json
import os
import warnings
from pathlib import Path

warnings.filterwarnings("ignore", message=".*mean pooling.*")  # Hinweis von fastembed zum mehrsprachigen Modell

RAG = Path(__file__).resolve().parent
ROOT = RAG.parent  # dein Repo
QUELLEN = RAG / "quellen.txt"
GOLD = RAG / "goldfragen.md"
DATEN = RAG / "daten"
STUECKE = DATEN / "stuecke.jsonl"
VEKTOREN = DATEN / "vektoren.npy"
INFO = DATEN / "info.json"

STANDARD_MODELL = "BAAI/bge-small-en-v1.5"


def _modell_vom_index() -> str | None:
    try:
        return json.loads(INFO.read_text(encoding="utf-8")).get("modell")
    except (OSError, ValueError):
        return None


# RAG_MODELL gesetzt: dieses Modell. Sonst das Modell, mit dem der Index gebaut wurde. Sonst der Standard.
# So sucht der MCP-Server immer mit dem Modell des Index, ohne Variable.
EMBED_MODELL = os.environ.get("RAG_MODELL") or _modell_vom_index() or STANDARD_MODELL
RERANK_MODELL = "Xenova/ms-marco-MiniLM-L-6-v2"
CACHE = os.environ.get("FASTEMBED_CACHE", os.path.expanduser("~/.cache/fastembed"))

CHUNK_GROESSE = int(os.environ.get("CHUNK_GROESSE", "150"))
RERANK = os.environ.get("RERANK", "1") != "0"
K = int(os.environ.get("K", "5"))
KANDIDATEN = 20  # so viele holt die Vektorsuche, bevor der Re-Ranker sortiert

_embed = None
_rerank = None


def einbetter():
    global _embed
    if _embed is None:
        from fastembed import TextEmbedding
        _embed = TextEmbedding(EMBED_MODELL, cache_dir=CACHE)
    return _embed


def reranker():
    global _rerank
    if _rerank is None:
        from fastembed.rerank.cross_encoder import TextCrossEncoder
        _rerank = TextCrossEncoder(RERANK_MODELL, cache_dir=CACHE)
    return _rerank
