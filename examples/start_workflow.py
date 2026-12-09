#!/usr/bin/env python3
"""Example script to start a DolphinScheduler workflow using the MCP client."""

import argparse
import asyncio
import json
import os
import sys

# For local development, add the repository root to the Python path
sys.path.append(".")

from examples.simple_client import MCPClient


async def main():
    """Start a process definition using MCP."""
    parser = argparse.ArgumentParser(description="Start a DolphinScheduler workflow")
    parser.add_argument("--project-code", type=int, required=True, help="Project code")
    parser.add_argument(
        "--process-definition-code", type=int, required=True, help="Process definition code"
    )
    parser.add_argument(
        "--schedule-time",
        type=str,
        default="",
        help="Schedule time (yyyy-MM-dd HH:mm:ss); empty means today",
    )
    parser.add_argument(
        "--failure-strategy",
        type=str,
        default="CONTINUE",
        help="Failure strategy (CONTINUE/END)",
    )
    parser.add_argument(
        "--warning-type",
        type=str,
        default="NONE",
        help="Warning type (NONE/SUCCESS/FAILURE/ALL)",
    )
    parser.add_argument(
        "--priority",
        type=str,
        default="MEDIUM",
        help="Process instance priority (HIGHEST/HIGH/MEDIUM/LOW/LOWEST)",
    )
    args = parser.parse_args()

    mcp_url = os.environ.get("MCP_URL", "http://localhost:8089/mcp")

    print(f"Connecting to MCP server at {mcp_url}")

    async with MCPClient(mcp_url) as client:
        parameters = {
            "projectCode": str(args.project_code),
            "processDefinitionCode": args.process_definition_code,
            "scheduleTime": args.schedule_time,
            "failureStrategy": args.failure_strategy,
            "warningType": args.warning_type,
            "processInstancePriority": args.priority,
        }

        print(
            f"Starting process definition {args.process_definition_code} "
            f"in project {args.project_code}"
        )
        response = await client.invoke_tool("write_start_process_instance", parameters)
        print(json.dumps(response, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    asyncio.run(main())
