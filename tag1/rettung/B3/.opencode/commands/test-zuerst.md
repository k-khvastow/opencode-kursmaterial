---
description: Erst ein roter Test zu einem Ticket (Agent tester, ändert nur tests/)
agent: tester
---
Ticket: $ARGUMENTS

Teststand jetzt:
!`.venv/bin/pytest | tail -1`

Schreib genau einen Test, der zeigt, dass das Ticket noch offen ist. Das Soll kommt aus `docs/richtlinien/`, nicht aus dem Code. Lass ihn laufen und zeig, dass er rot ist. Fix nichts in `src/`.
