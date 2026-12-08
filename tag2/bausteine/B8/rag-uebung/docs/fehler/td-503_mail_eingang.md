---
titel: TD-503 Mail-Eingang gestört
owner: plattform@hafenblick.example
datenklasse: intern
---

# TD-503 Mail-Eingang gestört

td-mail kann das Support-Postfach nicht abfragen. Neue Mails werden nicht zu Tickets. Das ist mindestens P2.

## Prüfen

1. Dashboard "td-mail" in Grafana: Wann war die letzte erfolgreiche Abfrage?
2. Log von td-mail nach `IMAP login failed` durchsuchen. Häufigste Ursache: Das Passwort des Postfachs wurde im Vault erneuert, td-mail wurde aber nicht neu gestartet.
3. td-mail neu starten. Danach holt er alle liegengebliebenen Mails nach.

Bleibt der Fehler, Ticket an Team Plattform, Label `td-mail`.
