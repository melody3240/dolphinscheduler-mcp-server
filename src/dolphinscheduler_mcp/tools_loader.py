"""Tool loader for DolphinScheduler MCP."""

import logging
import os

from fastmcp import FastMCP

logger = logging.getLogger(__name__)


def ensure_env_variables() -> None:
    """Log warnings if required environment variables are missing."""
    api_url = os.environ.get("DOLPHINSCHEDULER_API_URL")
    api_key = os.environ.get("DOLPHINSCHEDULER_API_KEY")

    if not api_url:
        logger.warning("DOLPHINSCHEDULER_API_URL environment variable is not set.")
        logger.warning("Using default URL from Config class.")
    else:
        logger.info("Using API URL: %s", api_url)

    if not api_key:
        logger.warning("DOLPHINSCHEDULER_API_KEY environment variable is not set.")
        logger.warning("Authentication to the DolphinScheduler API may fail.")
    else:
        logger.info("API Key is set and will be used for authentication")


def register_all_generated_tools(mcp: FastMCP) -> int:
    """Register all generated tools with FastMCP.

    Returns:
        Number of tools actually registered.
    """
    ensure_env_variables()
    try:
        from dolphinscheduler_mcp.tools_generated import register_all_tools

        return register_all_tools(mcp)
    except Exception:
        logger.exception("Error registering generated tools")
        raise
