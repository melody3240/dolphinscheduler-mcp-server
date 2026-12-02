"""DolphinScheduler MCP Server implementation using FastMCP."""

import logging
import os
import sys

from fastmcp import FastMCP

from .tools_loader import register_all_generated_tools as register_all_tools
from .config import Config

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    handlers=[logging.StreamHandler(sys.stderr)],
)

logger = logging.getLogger(__name__)

mcp = FastMCP(
    name="DolphinScheduler MCP",
    instructions="MCP interface for DolphinScheduler API",
)


def register_tools() -> None:
    """Register all tools with the MCP server."""
    api_url = os.environ.get("DOLPHINSCHEDULER_API_URL")
    api_key = os.environ.get("DOLPHINSCHEDULER_API_KEY")

    if api_url or api_key:
        config = Config()
        if api_url:
            logger.info("Using API URL from environment")
            config.api_url = api_url
        if api_key:
            logger.info("Using API key from environment")
            config.api_key = api_key

    try:
        logger.info("Registering tools...")
        count = register_all_tools(mcp)
        logger.info(f"Registered {count} tool modules successfully")
    except Exception as e:
        logger.error(f"Error registering tools: {e}", exc_info=True)


register_tools()


def run_server(
    host: str = "0.0.0.0", port: int = 8089, transport: str | None = None
) -> None:
    """Run the DolphinScheduler MCP server."""
    if transport is None:
        transport = os.environ.get("DOLPHINSCHEDULER_MCP_TRANSPORT", "stdio")

    logger.info(f"Starting DolphinScheduler MCP Server (transport={transport})")
    logger.info(f"API URL: {Config().api_url}")
    logger.info(f"API Key is {'set' if Config().has_api_key() else 'not set'}")

    try:
        if transport == "stdio":
            mcp.run(transport="stdio", show_banner=False)
        else:
            mcp.run(transport=transport, host=host, port=port, show_banner=False)
    except KeyboardInterrupt:
        logger.info("Server stopped by user")
    except Exception as e:
        logger.error(f"Error running server: {e}", exc_info=True)
        sys.exit(1)
