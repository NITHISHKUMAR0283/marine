class MCPClient:
    """Model Context Protocol client placeholder.

    In production, implement MCP transports and tools for model interaction.
    """

    def __init__(self) -> None:
        pass

    def call(self, tool: str, payload: dict) -> dict:
        return {"tool": tool, "ok": True, "echo": payload}


