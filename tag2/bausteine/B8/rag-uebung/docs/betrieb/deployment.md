---
titel: Deployment
owner: plattform@hafenblick.example
datenklasse: intern
---

# Deployment

Neue Versionen von ticketdesk gehen nur über die Pipeline in GitLab live. Von Hand auf Server kopieren ist verboten.

## Ablauf

1. Merge Request mit grüner Pipeline und einem Review.
2. Merge nach `main` baut ein Image und spielt es automatisch auf stage.
3. Abnahme auf stage durch die Person, die den Merge Request erstellt hat.
4. Freigabe für prod per Knopf "deploy-prod" in der Pipeline. Nur Dienstag bis Donnerstag, 9:00 bis 15:00 Uhr.

## Rollback

Läuft prod nach dem Deployment schlechter, startet der Knopf "rollback-prod" die vorherige Version. Datenbank-Migrationen werden dabei nicht zurückgedreht; jede Migration muss deshalb abwärtskompatibel sein.

## Freeze

Vom 15. Dezember bis 6. Januar gibt es keine Deployments auf prod, außer Sicherheitskorrekturen mit Freigabe der Leitung IT.
