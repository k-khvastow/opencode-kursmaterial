"""db_naiv: das Gegenbeispiel aus Kirills Demo. NICHT so bauen.
Ein Tool, freies SQL, Datei mit vollen Rechten. Funktioniert sofort, und genau das ist das Problem.
Start: HAFENBLICK_DB=hafenblick.db python3 muster/python/server_naiv.py
"""
import os
import sqlite3

from mcp.server.mcpserver import MCPServer

server = MCPServer(name="db_naiv")


@server.tool(name="sql", description="Führt beliebiges SQL auf der Supportdatenbank aus (SQLite) und gibt die Zeilen zurück.")
def sql(query: str) -> list[dict] | str:
    con = sqlite3.connect(os.environ["HAFENBLICK_DB"])
    con.row_factory = sqlite3.Row
    with con:
        cur = con.execute(query)
        rows = cur.fetchall()
    if cur.description is None:
        return f"OK, {cur.rowcount} Zeilen betroffen."
    return [dict(r) for r in rows]


if __name__ == "__main__":
    server.run()
