#!/usr/bin/env python3
"""Example script to list DolphinScheduler projects using the MCP client."""

import asyncio
import json
import os
import sys

# For local development, add the repository root to the Python path
sys.path.append(".")

from examples.simple_client import MCPClient


def extract_projects(response):
    """Pull the project list out of the tool result."""
    payload = response.get("data") if isinstance(response, dict) else None
    projects = payload.get("data") if isinstance(payload, dict) else None
    return projects if isinstance(projects, list) else []


async def main():
    """List all DolphinScheduler projects using MCP."""
    mcp_url = os.environ.get("MCP_URL", "http://localhost:8089/mcp")

    print(f"Connecting to MCP server at {mcp_url}")

    async with MCPClient(mcp_url) as client:
        response = await client.invoke_tool("list_all_projects")

        projects = extract_projects(response)
        if projects:
            print(f"Found {len(projects)} projects:")
            for project in projects:
                print(f"- {project.get('name')} (Code: {project.get('code')})")
        else:
            print("No projects found, raw response:")
            print(json.dumps(response, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    asyncio.run(main())
