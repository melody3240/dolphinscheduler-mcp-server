"""Main entry point for DolphinScheduler MCP."""

import os
import sys
from typing import List

from dotenv import load_dotenv

from .server import configure_logging, run_server


def main(args: List[str] = None) -> int:
    """Run the MCP server with the given arguments."""
    if args is None:
        args = sys.argv[1:]

    load_dotenv()
    host = "0.0.0.0"
    port = 8089

    if "DOLPHINSCHEDULER_MCP_HOST" in os.environ:
        host = os.environ["DOLPHINSCHEDULER_MCP_HOST"]
    if "DOLPHINSCHEDULER_MCP_PORT" in os.environ:
        try:
            port = int(os.environ["DOLPHINSCHEDULER_MCP_PORT"])
        except ValueError:
            print(
                f"Invalid port number in DOLPHINSCHEDULER_MCP_PORT: {os.environ['DOLPHINSCHEDULER_MCP_PORT']}",
                file=sys.stderr,
            )
            return 1

    if len(args) >= 1:
        host = args[0]
    if len(args) >= 2:
        try:
            port = int(args[1])
        except ValueError:
            print(f"Invalid port number: {args[1]}", file=sys.stderr)
            return 1

    configure_logging(os.environ.get("DOLPHINSCHEDULER_MCP_LOG_LEVEL", "INFO"))

    if "DOLPHINSCHEDULER_API_URL" not in os.environ:
        print("Warning: DOLPHINSCHEDULER_API_URL environment variable is not set.", file=sys.stderr)
    if "DOLPHINSCHEDULER_API_KEY" not in os.environ:
        print("Warning: DOLPHINSCHEDULER_API_KEY environment variable is not set.", file=sys.stderr)

    try:
        run_server(host=host, port=port)
        return 0
    except Exception as e:
        print(f"Error running server: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
