---
titel: Datenklassen
owner: it-sicherheit@hafenblick.example
datenklasse: intern
---

# Datenklassen

| Klasse | Beispiel | Darf zu externen Diensten (auch KI) |
|---|---|---|
| öffentlich | Webseite, Pressemitteilung | ja |
| intern | dieses Handbuch | nur zu freigegebenen Diensten mit AVV |
| vertraulich | Kundendaten, Ticketinhalte | nein, außer mit Freigabe des Datenschutzes |
| streng vertraulich | Zugangsdaten, Personalakten | nie |

Die Klasse steht oben in jeder Datei im Feld `datenklasse`. Fehlt sie, gilt "vertraulich".
