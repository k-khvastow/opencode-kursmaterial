# HANDOFF: Übergabe an eine neue Session

## Ziel

T-1003 ist gefixt: "Kundenportal nicht erreichbar" bekommt P1 wie in `docs/richtlinien/priorisierung.md`, alle Tests grün außer dem bekannten SLA-Feiertags-Test.

## Stand

- Branch: main · letzter Commit: "Block 3: Harness (...)"
- Tests: <letzte Zeile von .venv/bin/pytest, z. B. 2 failed, 10 passed>
- Erledigt: Harness (AGENTS.md, src/ und tests/AGENTS.md, CLAUDE.md, Agent tester, Command /test-zuerst), roter Test für T-1003 in tests/

## Entscheidungen (nicht neu verhandeln)

- Soll kommt aus `docs/richtlinien/`, nicht aus dem Code.
- Tests werden nicht angepasst, damit sie grün sind.

## Nächster Schritt

1. `.venv/bin/pytest -k t1003` laufen lassen, roten Test lesen.
2. Fix in `src/ticketdesk/priority.py`, bis der Test grün ist. Dann Diff lesen, committen mit `T-1003: ...`.

## Offen und Risiken

- SLA-Feiertags-Test ist rot (eigenes Ticket, nicht Teil von T-1003).

## Nicht anfassen

- `.env*`, `opencode.jsonc`, `.opencode/`, bestehende Tests
