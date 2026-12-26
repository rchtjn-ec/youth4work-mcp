"""Starter helper for the hosted Youth4work MCP server."""

MCP_URL = "https://mcp.youth4work.com/mcp"
DOCS = "https://mcp.youth4work.com/"


def main() -> None:
    print("Youth4work is a hosted MCP server.")
    print("Add this URL in Claude, ChatGPT, Cursor or any Streamable HTTP client:")
    print(MCP_URL)
    print("Docs:", DOCS)


if __name__ == "__main__":
    main()
