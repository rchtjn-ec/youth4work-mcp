# Youth4work MCP

Official hosted [Model Context Protocol](https://modelcontextprotocol.io/) server.

- MCP URL: `https://mcp.youth4work.com/mcp`
- Transport: Streamable HTTP
- Auth: OAuth. Public read-only endpoint needs no sign-in.
- Docs: https://mcp.youth4work.com/
- Guide: https://mcp.youth4work.com/llms.txt
- OpenAPI / API: https://mcp.youth4work.com/openapi.json
- Live version: 2.7.2

## Connect

```json
{
  "mcpServers": {
    "youth4work": {
      "url": "https://mcp.youth4work.com/mcp"
    }
  }
}
```

Claude Code:

```bash
claude mcp add --transport http youth4work https://mcp.youth4work.com/mcp
```

## What it does

MCP for Youth4work jobs, profiles, skill tests and employer hiring. Signed-in v2.7.2 plus a free public search endpoint.

This repository is a listing and starter wrapper. The server itself runs at the URL above.

## Registry

Official MCP Registry name: `com.youth4work/mcp`
