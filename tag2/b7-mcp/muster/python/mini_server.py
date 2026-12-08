import os, sqlite3
from mcp.server.mcpserver import MCPServer

server = MCPServer(name="db")

@server.tool(description="Zählt die offenen Tickets der Hafenblick.")
def anzahl_offen() -> int:
    con = sqlite3.connect(f"file:{os.environ['HAFENBLICK_DB']}?mode=ro", uri=True)
    return con.execute("SELECT count(*) FROM tickets WHERE status = 'offen'").fetchone()[0]

if __name__ == "__main__":
    server.run()
