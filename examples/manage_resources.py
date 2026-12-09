#!/usr/bin/env python3
"""Example script to manage DolphinScheduler resources using the MCP client."""

import argparse
import asyncio
import json
import os
import sys

# For local development, add the repository root to the Python path
sys.path.append(".")

from examples.simple_client import MCPClient


def extract_resources(response):
    """Pull the resource list out of the tool result."""
    payload = response.get("data") if isinstance(response, dict) else None
    resources = payload.get("data") if isinstance(payload, dict) else None
    return resources if isinstance(resources, list) else []


async def list_resources(client: MCPClient, args: argparse.Namespace) -> None:
    """List resources in a DolphinScheduler directory."""
    response = await client.invoke_tool(
        "query_resource_list",
        {"type": args.resource_type, "fullName": args.full_name},
    )

    resources = extract_resources(response)
    if resources:
        print(f"Found {len(resources)} resources:")
        for resource in resources:
            print(f"- {resource.get('name', 'Unknown')} ({resource.get('fullName', '')})")
    else:
        print("No resources found, raw response:")
        print(json.dumps(response, indent=2, ensure_ascii=False))


async def upload_resource(client: MCPClient, args: argparse.Namespace) -> None:
    """Create a text resource online."""
    stem, suffix = os.path.splitext(os.path.basename(args.file_path))
    with open(args.file_path, "r", encoding="utf-8") as file:
        content = file.read()

    response = await client.invoke_tool(
        "write_create_resource_file",
        {
            "type": args.resource_type,
            "fileName": stem,
            "suffix": suffix.lstrip("."),
            "content": content,
            "currentDir": args.current_dir,
        },
    )
    print(json.dumps(response, indent=2, ensure_ascii=False))


async def delete_resource(client: MCPClient, args: argparse.Namespace) -> None:
    """Delete a resource by its full name."""
    response = await client.invoke_tool(
        "write_delete_resource",
        {"fullName": args.full_name, "tenantCode": args.tenant_code},
    )
    print(json.dumps(response, indent=2, ensure_ascii=False))


async def main():
    """Manage DolphinScheduler resources using MCP."""
    parser = argparse.ArgumentParser(description="Manage DolphinScheduler resources")
    subparsers = parser.add_subparsers(dest="command", help="Command to execute")

    list_parser = subparsers.add_parser("list", help="List resources")
    list_parser.add_argument(
        "--full-name", type=str, default="", help="Directory full name (empty for root)"
    )
    list_parser.add_argument(
        "--resource-type", type=str, default="FILE", choices=["FILE", "UDF"]
    )

    upload_parser = subparsers.add_parser("upload", help="Upload a text resource")
    upload_parser.add_argument("--file-path", type=str, required=True)
    upload_parser.add_argument(
        "--current-dir", type=str, default="/", help="Target directory (default: /)"
    )
    upload_parser.add_argument(
        "--resource-type", type=str, default="FILE", choices=["FILE", "UDF"]
    )

    delete_parser = subparsers.add_parser("delete", help="Delete a resource")
    delete_parser.add_argument("--full-name", type=str, required=True)
    delete_parser.add_argument("--tenant-code", type=str, default=None)

    args = parser.parse_args()

    mcp_url = os.environ.get("MCP_URL", "http://localhost:8089/mcp")

    print(f"Connecting to MCP server at {mcp_url}")

    async with MCPClient(mcp_url) as client:
        if args.command == "list":
            await list_resources(client, args)
        elif args.command == "upload":
            await upload_resource(client, args)
        elif args.command == "delete":
            await delete_resource(client, args)
        else:
            parser.print_help()


if __name__ == "__main__":
    asyncio.run(main())
