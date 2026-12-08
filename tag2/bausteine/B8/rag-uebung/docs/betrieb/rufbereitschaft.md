---
titel: Rufbereitschaft Plattform
owner: plattform@hafenblick.example
datenklasse: intern
---

# Rufbereitschaft Plattform

Außerhalb der Geschäftszeiten ist immer eine Person aus dem Team Plattform in Bereitschaft. Der Plan liegt im Kalender "td-bereitschaft", Wechsel ist montags um 9:00 Uhr.

## Was die Bereitschaft darf

- Dienste von ticketdesk auf prod neu starten (td-web, td-api, td-mail, td-worker).
- Die Datenbank td-db auf prod neu starten oder auf das Replikat umschalten, aber nur nach telefonischer Freigabe durch die zweite Person der Bereitschaft (Vier-Augen-Prinzip).
- Ein Wartungsbanner im Portal setzen.

## Was die Bereitschaft nicht darf

- Neue Versionen deployen. Ausnahme: ein Rollback auf die letzte bekannte gute Version.
- Daten in td-db von Hand ändern.

## Erreichbarkeit

Die Bereitschaft muss innerhalb von 10 Minuten zurückrufen und innerhalb von 30 Minuten am Rechner sein. Telefonnummer: Bereitschaftshandy, steht im Kalendereintrag.

## Nachbereitung

Jeder nächtliche Einsatz bekommt am nächsten Arbeitstag ein Ticket mit dem Label `bereitschaft` und eine kurze Ursache.
