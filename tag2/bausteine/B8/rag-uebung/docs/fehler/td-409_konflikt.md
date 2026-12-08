---
titel: TD-409 Bearbeitungskonflikt
owner: plattform@hafenblick.example
datenklasse: intern
---

# TD-409 Bearbeitungskonflikt

**Meldung:** `TD-409 Das Ticket wurde inzwischen von jemand anderem geändert.`

## Ursache

Zwei Personen haben dasselbe Ticket gleichzeitig offen. Die erste speichert, danach ist der Stand der zweiten veraltet. ticketdesk lehnt das zweite Speichern ab, damit nichts überschrieben wird. Das ist kein Programmfehler.

## Was tun

1. Eigenen Text in die Zwischenablage kopieren.
2. Ticket neu laden (F5). Die Änderung der anderen Person ist jetzt sichtbar.
3. Text wieder einfügen und speichern.

Tritt TD-409 bei einer einzelnen Person ständig auf, ohne dass andere das Ticket öffnen, ist meist ein zweiter Browser-Tab schuld.
