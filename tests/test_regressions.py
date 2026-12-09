"""回归测试：覆盖配置、客户端与工具注册的修复。"""

import asyncio
import os
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from dolphinscheduler_mcp import cli, server
from dolphinscheduler_mcp.client import DolphinSchedulerClient
from dolphinscheduler_mcp.config import Config
from dolphinscheduler_mcp.fastmcp_compat import get_declared_names
from dolphinscheduler_mcp.tools_generated import SKIP_TOOLS


class TestConfigRegressions(unittest.TestCase):
    def setUp(self):
        Config._instance = None
        os.environ.pop("DOLPHINSCHEDULER_API_URL", None)
        os.environ.pop("DOLPHINSCHEDULER_API_KEY", None)

    def tearDown(self):
        Config._instance = None

    def test_api_key_none_clears_env(self):
        config = Config()
        config.api_key = "abc"
        self.assertEqual(os.environ.get("DOLPHINSCHEDULER_API_KEY"), "abc")
        config.api_key = None
        self.assertIsNone(os.environ.get("DOLPHINSCHEDULER_API_KEY"))

    def test_env_overrides_mcp_settings(self):
        """显式环境变量应优先于 Cursor/Roo 设置文件。"""
        with patch(
            "dolphinscheduler_mcp.config.get_env_from_mcp_settings",
            return_value={
                "DOLPHINSCHEDULER_API_URL": "http://settings-url",
                "DOLPHINSCHEDULER_API_KEY": "settings-key",
            },
        ):
            os.environ["DOLPHINSCHEDULER_API_URL"] = "http://env-url"
            os.environ["DOLPHINSCHEDULER_API_KEY"] = "env-key"
            Config._instance = None
            config = Config()

        self.assertEqual(config.api_url, "http://env-url")
        self.assertEqual(config.api_key, "env-key")

    def test_mcp_settings_used_when_env_missing(self):
        """没有环境变量时才回退到设置文件。"""
        with patch(
            "dolphinscheduler_mcp.config.get_env_from_mcp_settings",
            return_value={
                "DOLPHINSCHEDULER_API_URL": "http://settings-url",
                "DOLPHINSCHEDULER_API_KEY": "settings-key",
            },
        ):
            Config._instance = None
            config = Config()

        self.assertEqual(config.api_url, "http://settings-url")
        self.assertEqual(config.api_key, "settings-key")

    def test_cli_args_override_env(self):
        os.environ["DOLPHINSCHEDULER_API_URL"] = "http://env-value"
        with patch.object(server.mcp, "run"), patch.object(
            sys,
            "argv",
            ["prog", "--api-url", "http://cli-value", "--api-key", "cli-key"],
        ):
            cli.main()
        self.assertEqual(Config().api_url, "http://cli-value")
        self.assertEqual(Config().api_key, "cli-key")


class TestClientRegressions(unittest.IsolatedAsyncioTestCase):
    async def asyncTearDown(self):
        await DolphinSchedulerClient.close_shared_session()

    async def test_shared_session_with_timeout(self):
        c1, c2 = DolphinSchedulerClient(), DolphinSchedulerClient()
        s1 = await c1._ensure_session()
        s2 = await c2._ensure_session()
        self.assertIs(s1, s2)
        self.assertEqual(s1.timeout.total, 30)
        await c1.close()
        self.assertIsNone(c1.session)
        self.assertIs(await c1._ensure_session(), s1)


class TestToolRegistration(unittest.TestCase):
    def test_count_and_skip_list(self):
        with patch.object(server.mcp, "run"):
            server.run_server()
        names = {t.name for t in asyncio.run(server.mcp.list_tools())}
        # 注册数 = 声明数 - 跳过数；名单过期时会自动失败
        self.assertEqual(len(names), len(get_declared_names()) - len(SKIP_TOOLS))
        self.assertFalse(SKIP_TOOLS & names)
        # 核心能力仍需保留
        for name in (
            "query_project_list_paging",
            "list_all_projects",
            "query_process_instance_list",
            "write_start_process_instance",
            "get_project_parameter_by_code",
        ):
            self.assertIn(name, names)
        # 系统管理类默认关闭
        self.assertNotIn("write_create_user", names)
        self.assertNotIn("create_k8s_namespace", names)
