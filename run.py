#!/usr/bin/env python
"""DolphinScheduler MCP Server 启动脚本（兼容旧用法）。"""

import sys

from dolphinscheduler_mcp.cli import main

if __name__ == "__main__":
    sys.exit(main())
