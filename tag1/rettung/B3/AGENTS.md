# ticketdesk (Hafenblick Software GmbH, fiktiv)

Python 3.10+, FastAPI, pytest. Überblick: `docs/architektur.md`. Ordnerregeln: `src/AGENTS.md`, `tests/AGENTS.md`.

- Tests: `.venv/bin/pytest`, einzeln: `.venv/bin/pytest tests/test_sla.py -k <name>`
- Code und Bezeichner Englisch, Doku und Commits Deutsch, Ticket-ID vorne (`T-1003: ...`).
- Fachregeln (Priorität, SLA) stehen in `docs/richtlinien/`. Code folgt der Doku.
- Tests nie abschwächen oder an fehlerhaften Code anpassen.
- Keine Secrets (`.env`) und keine Personendaten aus `data/` lesen oder ausgeben.
- Kein `git push`.
