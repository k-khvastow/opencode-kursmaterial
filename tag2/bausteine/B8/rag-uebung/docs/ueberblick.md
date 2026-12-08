---
titel: Überblick ticketdesk
owner: plattform@hafenblick.example
datenklasse: intern
---

# Überblick ticketdesk

ticketdesk ist das Ticketsystem der Hafenblick Logistik GmbH. Kund:innen melden Störungen per Mail an support@hafenblick.example oder im Webportal. Intern arbeiten drei Teams damit: First Level (Annahme und Einstufung), Second Level (Fachteams) und Plattform (Betrieb von ticketdesk selbst).

## Bausteine

- **td-web**: das Webportal und die Oberfläche für Agents.
- **td-api**: die REST-Schnittstelle, die td-web und alle Integrationen nutzen.
- **td-mail**: holt Mails aus dem Support-Postfach und legt daraus Tickets an.
- **td-db**: die Datenbank (PostgreSQL 16), ein Primärserver und ein Replikat.
- **td-worker**: Hintergrundjobs, zum Beispiel Erinnerungen, Exporte und das Schließen alter Tickets.

## Umgebungen

| Umgebung | Zweck | Adresse |
|---|---|---|
| dev | Entwicklung, darf kaputtgehen | td-dev.hafenblick.example |
| stage | Abnahme mit Kopie anonymisierter Daten | td-stage.hafenblick.example |
| prod | echte Kund:innen | td.hafenblick.example |

Wer etwas an prod ändert, folgt dem Deployment-Ablauf und meldet sich vorher im Kanal #td-betrieb.
