---
titel: Umgebungsvariablen von ticketdesk
owner: plattform@hafenblick.example
datenklasse: intern
---

# Umgebungsvariablen von ticketdesk

Alle Dienste lesen ihre Einstellungen aus Umgebungsvariablen. Geheimnisse (Passwörter, Tokens) stehen nie hier, sondern im Vault.

| Variable | Dienst | Standard | Bedeutung |
|---|---|---|---|
| `TD_DB_URL` | alle | keiner | Verbindung zur Datenbank, kommt aus dem Vault |
| `TD_MAIL_POLL_SEKUNDEN` | td-mail | 60 | Wie oft td-mail das Support-Postfach abfragt. Kleinere Werte bringen Tickets schneller, belasten aber den Mailserver. Unter 15 wird der Wert ignoriert. |
| `TD_AUTO_CLOSE_TAGE` | td-worker | 14 | Tickets im Status "Gelöst" werden nach so vielen Tagen ohne Antwort geschlossen. |
| `TD_EXPORT_MAX_ZEILEN` | td-api | 50000 | Obergrenze für einen CSV-Export. |
| `TD_SLA_WARNUNG_PROZENT` | td-worker | 80 | Ab diesem Anteil der SLA-Zeit wird gewarnt. |
| `TD_LOG_LEVEL` | alle | info | debug, info, warn oder error |

Änderungen an prod laufen über das Repo `td-deploy` und die Pipeline, nie direkt auf dem Server.
