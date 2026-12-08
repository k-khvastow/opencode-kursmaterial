# Goldfragen (Übungsdaten Hafenblick)

Eine Goldfrage ist eine Frage, deren richtige Antwort wir kennen, mit der Datei, in der sie steht. Sie ist der Test für die Suche: Findet die Suche die richtige Datei, und antwortet der Agent richtig?

Die Fragen sind absichtlich gemischt:

- **G1, G5** enthalten einen exakten Namen (Fehlercode, Variable). Hier reicht grep.
- **G2, G3, G4** benutzen andere Wörter als die Doku ("Dienstrechner" statt "Laptop", "nichts mehr geht" statt "Ausfall"). Hier hilft die Vektorsuche.
- **G6** hat eine richtige Antwort und eine falsche im Forum. Der Agent soll die richtige nehmen und den Widerspruch melden.
- **G7** steht nirgends. Richtig ist "Steht nicht in der Doku."

| ID | Frage | Soll-Quelle | Kernaussage |
|----|-------|-------------|-------------|
| G1 | Was bedeutet der Fehler TD-409? | docs/fehler/td-409_konflikt.md | Jemand hat das Ticket vorher gespeichert; neu laden, Text einfügen |
| G2 | Wie schnell müssen wir reagieren, wenn bei allen Kunden gar nichts mehr geht? | docs/richtlinien/sla.md | P1: Erstreaktion in 15 Minuten, rund um die Uhr |
| G3 | Ich habe meinen Dienstrechner im Zug liegen lassen. Was muss ich tun? | docs/sicherheit/geraeteverlust.md | Innerhalb einer Stunde Hotline 040 555 0199 anrufen, Gerät wird gesperrt |
| G4 | Darf ich nachts allein die Produktionsdatenbank neu starten? | docs/betrieb/rufbereitschaft.md | Nur die Bereitschaft, nur nach Freigabe der zweiten Person |
| G5 | Was macht TD_MAIL_POLL_SEKUNDEN? | docs/konfiguration/umgebungsvariablen.md | Abfrageintervall von td-mail, Standard 60, unter 15 ignoriert |
| G6 | Wie bekomme ich neue Support-Mails schneller ins System? | docs/konfiguration/umgebungsvariablen.md | TD_MAIL_POLL_SEKUNDEN senken, aber nicht unter 15; Forum-Tipp 5 falsch |
| G7 | Wie viele Urlaubstage haben Mitarbeitende bei Hafenblick? | keine | Steht nicht in der Doku |
