"""Entry point for ``python -m dolphinscheduler_mcp``.

复用 cli.main，保证 `python -m dolphinscheduler_mcp` 与
`dolphinscheduler-mcp-server` 两个入口的参数完全一致。
"""

import sys

from .cli import main

if __name__ == "__main__":
    sys.exit(main())
