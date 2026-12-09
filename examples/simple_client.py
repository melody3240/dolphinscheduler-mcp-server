#!/usr/bin/env python
"""Minimal MCP client shared by the example scripts.

直接复用 ``fastmcp.Client`` 处理 MCP 握手与 JSON-RPC 细节，示例脚本只需要
关心工具名和参数。
"""

import asyncio
import json
import os
from typing import Any, Dict, Optional

from fastmcp import Client


class MCPClient:
    """A thin wrapper around ``fastmcp.Client``."""

    def __init__(self, url: str):
        """Initialize the MCP client.

        Args:
            url: The URL of the MCP server, e.g. http://localhost:8089/mcp.
        """
        self.url = url
        self._client: Optional[Client] = None

    async def __aenter__(self):
        """Enter the async context manager and connect to the server."""
        self._client = Client(self.url)
        await self._client.__aenter__()
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """Exit the async context manager and close the connection."""
        if self._client is not None:
            await self._client.__aexit__(exc_type, exc_val, exc_tb)
            self._client = None

    async def invoke_tool(
        self, tool_name: str, arguments: Optional[Dict[str, Any]] = None
    ) -> Any:
        """Invoke a tool on the MCP server.

        Args:
            tool_name: The name of the tool to invoke.
            arguments: Optional arguments for the tool.

        Returns:
            The structured result returned by the tool.
        """
        if self._client is None:
            raise RuntimeError("MCPClient must be used as an async context manager")

        result = await self._client.call_tool(tool_name, arguments or {})
        return result.data


async def main():
    """List all DolphinScheduler projects through the MCP server."""
    mcp_url = os.environ.get("MCP_URL", "http://localhost:8089/mcp")

    print(f"Connecting to MCP server at {mcp_url}")

    async with MCPClient(mcp_url) as client:
        response = await client.invoke_tool("list_all_projects")
        print(json.dumps(response, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    asyncio.run(main())
