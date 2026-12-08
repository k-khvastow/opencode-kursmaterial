---
titel: Backup und Wiederherstellung
owner: plattform@hafenblick.example
datenklasse: intern
---

# Backup und Wiederherstellung

## Was gesichert wird

- td-db: jede Nacht um 2:00 Uhr ein vollständiges Backup, dazu fortlaufend die Transaktionslogs (Point-in-Time-Recovery).
- Anhänge von Tickets: jede Nacht inkrementell in den Objektspeicher.

Backups werden 35 Tage aufbewahrt, das Monatsende-Backup 12 Monate.

## Wiederherstellen

Eine Wiederherstellung auf prod ist ein P1-Einsatz. Sie läuft immer zuerst auf stage zur Probe. Der Datenbankserver wird dafür gestoppt; plane mit 45 Minuten Ausfall.

## Test

Einmal im Quartal stellt das Team Plattform ein zufälliges Backup auf stage wieder her und dokumentiert die Dauer im Ticket mit dem Label `restore-test`.
