"""mitschnitt.py: Zeigt, was zwischen OpenCode und einem MCP-Server über stdio hin und her geht.
Startet den Server, schickt die drei Nachrichten, die OpenCode auch schickt, und druckt alles mit.
Nur Python-Standardbibliothek. Läuft mit jedem lokalen MCP-Server (Python, Java, ...).

Aufruf (Umgebungsvariablen werden an den Server weitergereicht):
  python3 mitschnitt.py <tool> '<argumente als JSON>' -- <Startbefehl des Servers>
Beispiele:
  HAFENBLICK_DB=hafenblick.db python3 mitschnitt.py anzahl_offen '{}' -- .venv/bin/python mcp/db/server.py
  HAFENBLICK_DB=hafenblick.db python3 mitschnitt.py ticket '{"id": "T-1001"}' -- java -jar mcp/db/target/db-mcp.jar
"""
import json
import subprocess
import sys

if "--" not in sys.argv or sys.argv.index("--") != 3:
    sys.exit(__doc__)
tool, argumente, befehl = sys.argv[1], json.loads(sys.argv[2]), sys.argv[4:]
server = subprocess.Popen(befehl, stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, encoding="utf-8")


def senden(nachricht, erklaerung):
    zeile = json.dumps(nachricht, ensure_ascii=False)
    print(f"\n== {erklaerung}\n>> OpenCode an Server:\n{json.dumps(nachricht, ensure_ascii=False, indent=2)}")
    server.stdin.write(zeile + "\n")
    server.stdin.flush()


def empfangen():
    zeile = server.stdout.readline()
    if not zeile:
        sys.exit("\n!! Der Server hat nichts geantwortet. Fehlermeldung steht oben (stderr). "
                 "Häufig: Paket fehlt, Umgebungsvariable fehlt, oder der Server schreibt etwas anderes auf stdout.")
    try:
        antwort = json.loads(zeile)
    except json.JSONDecodeError:
        sys.exit(f"\n!! Keine JSON-Zeile auf stdout: {zeile.strip()!r}\n   stdout gehört dem Protokoll: kein print, kein System.out im Server.")
    print(f"<< Server an OpenCode:\n{json.dumps(antwort, ensure_ascii=False, indent=2)}")
    return antwort


senden({"jsonrpc": "2.0", "id": 1, "method": "initialize",
        "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "mitschnitt", "version": "1"}}},
       "1. Begrüßung: Welche Protokollversion, was kannst du?")
empfangen()
senden({"jsonrpc": "2.0", "method": "notifications/initialized"}, "Bestätigung (eine Benachrichtigung, darauf kommt keine Antwort)")
senden({"jsonrpc": "2.0", "id": 2, "method": "tools/list"}, "2. Welche Tools hast du? (Das liest später das Modell.)")
empfangen()
senden({"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": tool, "arguments": argumente}},
       f"3. Tool {tool} aufrufen (Das macht OpenCode, wenn das Modell es will.)")
empfangen()
server.stdin.close()
server.wait(timeout=10)
