# DolphinScheduler MCP Server

把 Apache DolphinScheduler 的 REST API 封装成 MCP 工具，让 Cursor、Claude Desktop 等 AI 客户端可以直接分析项目、工作流、任务实例和执行日志，也能完成启停、创建、修改等运维操作。

仓库：<https://github.com/melody3240/dolphinscheduler-mcp-server>
二次开发自：<https://github.com/ocean-zhc/dolphinscheduler-mcp>

## 特性

- **135 个工具**：覆盖项目、工作流、任务、实例、调度、数据源、告警等核心接口
- **分析导向**：能查 DAG、节点参数、实例变量、任务日志和错误命令
- **标准协议**：基于 FastMCP 4.x，支持 stdio / HTTP / SSE
- **参数可读**：每个参数都带中文 description，模型更容易填对

## 环境要求

- Python >= 3.11
- Apache DolphinScheduler 3.x（基于 3.3.0 的 OpenAPI 规范生成，适用于接口兼容的 3.x）

## 安装

### 方式一：让 AI 帮你安装

把下面这段直接发给 Cursor / Claude Code 等 agent：

```text
请帮我安装并配置 DolphinScheduler MCP Server：
仓库 https://github.com/melody3240/dolphinscheduler-mcp-server，需要 Python >= 3.11。

1. 确认 Python >= 3.11，克隆仓库，创建 .venv，并用 .venv 里的 pip 执行 pip install -e .
2. 问我 DolphinScheduler 的 API 地址和 Token，不要猜测，也不要写进会提交到 Git 的文件。
3. 在 Cursor/Claude Desktop 的 mcpServers 中加入 dolphinscheduler：command 用 .venv 里 python 的绝对路径（Windows 下 JSON 路径用 / 或 \\），args 为 ["-m", "dolphinscheduler_mcp"]，env 填上面两个值；默认 stdio，客户端启动时会自动拉起服务。找不到配置文件就问我。
4. 用 .venv 里的 dolphinscheduler-mcp-server --help 验证；重启客户端，确认能看到工具列表，并调用 list_all_projects 验证 API 地址和 Token 可用，失败就把报错贴给我。
```

需要 HTTP 模式时，把启动命令换成 `dolphinscheduler-mcp-server --transport http --port 8089`，客户端地址填 `http://127.0.0.1:8089/mcp`，并保证进程常驻。

### 方式二：手动安装

```bash
git clone https://github.com/melody3240/dolphinscheduler-mcp-server.git
cd dolphinscheduler-mcp-server
python -m venv .venv
```

激活虚拟环境并安装。

Windows PowerShell：

```powershell
.\.venv\Scripts\Activate.ps1
pip install -e .
```

macOS / Linux：

```bash
source .venv/bin/activate
pip install -e .
```

验证：

```bash
dolphinscheduler-mcp-server --help
```

也可以直接 `pip install git+https://github.com/melody3240/dolphinscheduler-mcp-server.git`，装到当前 Python 环境。

## 配置

| 环境变量 | 说明 | 默认值 |
|---|---|---|
| `DOLPHINSCHEDULER_API_URL` | DolphinScheduler API 地址 | `http://localhost:12345/dolphinscheduler` |
| `DOLPHINSCHEDULER_API_KEY` | 认证 Token | 无 |
| `DOLPHINSCHEDULER_MCP_TRANSPORT` | 传输方式：`stdio` / `http` / `sse` / `streamable-http` | `stdio` |
| `DOLPHINSCHEDULER_MCP_HOST` | HTTP 模式绑定地址 | `0.0.0.0` |
| `DOLPHINSCHEDULER_MCP_PORT` | HTTP 模式端口 | `8089` |
| `DOLPHINSCHEDULER_MCP_LOG_LEVEL` | 日志级别 | `INFO` |

优先级：命令行参数 > 环境变量 / `.env` > 默认值。

在项目根目录放一个 `.env`：

```dotenv
DOLPHINSCHEDULER_API_URL=http://your-ds:12345/dolphinscheduler
DOLPHINSCHEDULER_API_KEY=your-token
```

或用命令行参数覆盖：

```bash
dolphinscheduler-mcp-server --api-url http://ds:12345/dolphinscheduler --api-key <token>
```

## 接入客户端

### stdio（本地客户端，推荐）

Cursor 写在 `mcp.json`，Claude Desktop 写在 `claude_desktop_config.json`：

```json
{
  "mcpServers": {
    "dolphinscheduler": {
      "command": "/absolute/path/to/.venv/bin/python",
      "args": ["-m", "dolphinscheduler_mcp"],
      "env": {
        "DOLPHINSCHEDULER_API_URL": "http://ds:12345/dolphinscheduler",
        "DOLPHINSCHEDULER_API_KEY": "<token>"
      }
    }
  }
}
```

Windows 的 `command` 是 `<项目目录>/.venv/Scripts/python.exe`，JSON 里建议用正斜杠。

配置好后，客户端启动时会自动拉起服务；`dolphinscheduler-mcp-server` 命令只用于手动调试。stdio 模式下日志走 stderr，stdout 是 MCP 协议通道。

### HTTP（远程或多个客户端）

```bash
dolphinscheduler-mcp-server --transport http --host 0.0.0.0 --port 8089
```

客户端地址填 `http://<host>:8089/mcp`。HTTP 模式需要自己保证进程常驻。

### Docker

```bash
# 先设置 DOLPHINSCHEDULER_API_KEY 环境变量
docker compose up --build -d
```

按需修改 `docker-compose.yml` 里的 `DOLPHINSCHEDULER_API_URL`。容器已配置 `restart: unless-stopped`。

## 工具能力

当前注册 **135 个工具**：查询分析 80 个，写操作 55 个。重复实现、UI 辅助、低频和系统管理接口默认不注册；需要时从 `src/dolphinscheduler_mcp/tools_generated/__init__.py` 的 `SKIP_TOOLS` 中删掉对应名称即可恢复。

### 查询分析（80 个）

| 类别 | 能力 |
|---|---|
| 项目与权限 | 查项目列表、详情、授权级别、依赖项目、授权用户 |
| 工作流定义与 DAG | 查定义列表/详情/版本、变量、视图树、节点列表、批量节点映射 |
| 工作流实例 | 查实例列表/详情、甘特图、实例变量、子流程、耗时 TopN |
| 任务定义与实例 | 查任务定义列表/详情/版本、任务实例列表、状态统计 |
| 执行分析 | 状态统计、错误命令、待执行命令、队列状态、执行中工作流 |
| 告警 | 查告警组、告警插件实例 |
| 审计与血缘 | 查审计日志、血缘关系、上下游依赖任务 |
| 数据源与资源 | 查数据源元数据、资源列表 |

### 写操作（55 个）

| 类别 | 能力 |
|---|---|
| 项目 | 创建/修改/删除项目 |
| 工作流与任务 | 创建/修改/删除流程定义、任务定义，启停工作流，上下线调度 |
| 调度 | 创建/修改/删除定时调度 |
| 数据源 | 创建/修改/删除数据源、连接测试 |
| 资源 | 上传/修改/删除资源、创建目录 |

### 典型分析链路

```text
项目        query_project_list_paging
工作流      query_process_definition_list_paging
DAG/节点    query_process_definition_view_tree / get_task_list_by_process_definition_code
节点参数    query_task_definition_detail
失败实例    query_process_instance_list（stateType=FAILURE）
失败任务    query_tasks_by_process_instance
报错日志    query_task_log / list_error_command
```

命名约定：全部 snake_case；早期工具用 `create_*` / `update_*` / `delete_*`，OpenAPI 批量生成的写工具统一 `write_*` 前缀。

## 开发

```bash
pip install -r requirements-dev.txt
python -m pytest tests/ -q
python scripts/check_env.py   # 检查 API 地址、Token 和客户端配置
```

目录结构：

```text
src/dolphinscheduler_mcp/
  cli.py            命令行入口
  server.py         FastMCP 实例与启动
  client.py         DolphinScheduler HTTP 客户端
  config.py         配置与优先级
  tools_generated/  按 API 分组的工具实现
tests/              回归测试
scripts/check_env.py
```

## 常见问题

- **`command not found`**：用 `.venv` 里 Python 的绝对路径，或先激活虚拟环境。
- **401 / 权限错误**：检查 `DOLPHINSCHEDULER_API_KEY` 是否有效。
- **查询调度返回 10080**：`query_schedule_list_paging` 必须传 `processDefinitionCode`。
- **Windows 配置不生效**：JSON 路径用 `/`，或把 `\` 写成 `\\`。

## 致谢

原始项目：[ocean-zhc/dolphinscheduler-mcp](https://github.com/ocean-zhc/dolphinscheduler-mcp)

## License

Apache License 2.0
