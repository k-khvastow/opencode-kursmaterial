// Der kleinste Server aus Phase 4 (Java). Start ohne Maven-Build: java -cp <jars> MiniServer.java
import io.modelcontextprotocol.json.McpJsonDefaults;
import io.modelcontextprotocol.server.McpServer;
import io.modelcontextprotocol.server.McpServerFeatures.SyncToolSpecification;
import io.modelcontextprotocol.server.transport.StdioServerTransportProvider;
import io.modelcontextprotocol.spec.McpSchema.*;
import java.sql.DriverManager;
import java.util.Map;

public class MiniServer {
    public static void main(String[] args) {
        var anzahlOffen = SyncToolSpecification.builder()
            .tool(Tool.builder("anzahl_offen", Map.of("type", "object"))
                .description("Zählt die offenen Tickets der Hafenblick.").build())
            .callHandler((exchange, req) -> {
                var url = "jdbc:sqlite:file:" + System.getenv("HAFENBLICK_DB") + "?mode=ro";
                try (var con = DriverManager.getConnection(url);
                     var rs = con.createStatement().executeQuery("SELECT count(*) FROM tickets WHERE status = 'offen'")) {
                    return CallToolResult.builder().addTextContent(String.valueOf(rs.getInt(1))).build();
                } catch (Exception e) {
                    return CallToolResult.builder().addTextContent("Datenbank nicht lesbar.").isError(true).build();
                }
            }).build();
        McpServer.sync(new StdioServerTransportProvider(McpJsonDefaults.getMapper()))
            .serverInfo("db", "1.0.0")
            .capabilities(ServerCapabilities.builder().tools(false).build())
            .tools(anzahlOffen)
            .build();
    }
}
