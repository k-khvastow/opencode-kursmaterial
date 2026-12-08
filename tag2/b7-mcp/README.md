# Block 7: Kirills Aufgabe, ein MCP-Server für die Hafenblick-Supportdatenbank

Alle Daten sind erfunden (fiktive Firma Hafenblick, fiktive Kunden).

| Datei | Was |
|---|---|
| `hafenblick.db` | Die Datenbank: eine SQLite-Datei. Kein Server, kein Docker, kein Passwort |
| `seed.sql` | Woraus `hafenblick.db` gebaut ist: Tabellen `kunden`, `tickets`, `kommentare` |
| `docs/priorisierung.md` | Die Richtlinie P1 bis P4 für die Triage |
| `mitschnitt.py` | Zeigt die echten Nachrichten zwischen OpenCode und deinem Server |
| `muster/` | Musterlösung, nur wenn du feststeckst. Dazu `muster/skill_ticket-db.md`: dieselbe Aufgabe als Skill statt MCP-Server |

**Start:** In diesem Ordner `git init`, dann `opencode`, dann Prompt **P7.A** aus der Prompt-Bibliothek.

**Datenbank zurücksetzen** (nach der Triage, oder wenn etwas kaputt ist):

```
rm -f hafenblick.db && python3 -c "import sqlite3; sqlite3.connect('hafenblick.db').executescript(open('seed.sql', encoding='utf-8').read())"
```

Windows: `del hafenblick.db`, dann `py -c "..."` mit demselben Inhalt.
