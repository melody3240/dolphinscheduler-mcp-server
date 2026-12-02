# DolphinScheduler MCP Server

一个只读的 DolphinScheduler MCP Server，把 DolphinScheduler REST API 的查询能力暴露为 MCP Tools，供 AI Agent 做项目、工作流、参数、执行记录和数据质量分析。

## 环境要求

- Python >= 3.11（依赖 fastmcp 4.2.6）
- Apache DolphinScheduler（当前 API 规范对应 3.3.0）

## 本地安装

```bash
cd dolphinscheduler-mcp
python -m venv .venv
```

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

验证安装：
```bash
ds-mcp --help
```

## 配置

| 环境变量 | 说明 | 默认值 |
|---|---|---|
| `DOLPHINSCHEDULER_API_URL` | DolphinScheduler API 地址 | `http://localhost:12345/dolphinscheduler` |
| `DOLPHINSCHEDULER_API_KEY` | 认证 Token | 无 |
| `DOLPHINSCHEDULER_MCP_TRANSPORT` | 传输方式：`stdio` / `http` / `sse` / `streamable-http` | `stdio` |
| `DOLPHINSCHEDULER_MCP_HOST` | HTTP 模式绑定地址 | `0.0.0.0` |
| `DOLPHINSCHEDULER_MCP_PORT` | HTTP 模式端口 | `8089` |
| `DOLPHINSCHEDULER_MCP_LOG_LEVEL` | 日志级别 | `INFO` |

也可以用命令行参数覆盖，例如：

```bash
ds-mcp --api-url http://ds:12345/dolphinscheduler --api-key <token>
```

## 运行

### stdio（默认，用于 Cursor / Claude Desktop 等本地客户端）

```bash
ds-mcp
```

客户端配置示例（Cursor `mcp.json`）：

```json
{
  "mcpServers": {
    "dolphinscheduler": {
      "command": "d:/workSpace/code/dolphinscheduler-mcp/.venv/Scripts/python.exe",
      "args": ["-m", "dolphinscheduler_mcp"],
      "env": {
        "DOLPHINSCHEDULER_API_URL": "http://ds:12345/dolphinscheduler",
        "DOLPHINSCHEDULER_API_KEY": "<token>"
      }
    }
  }
}
```

stdio 模式下日志走 stderr，stdout 是 MCP 协议通道。

### HTTP（用于远程客户端）

```bash
ds-mcp --transport http --host 0.0.0.0 --port 8089
```

访问地址：`http://localhost:8089/mcp`

### Docker

```bash
docker compose up --build -d
```

需要设置 `DOLPHINSCHEDULER_API_KEY` 环境变量，并按需修改 `docker-compose.yml` 中的 `DOLPHINSCHEDULER_API_URL`。

## 工具能力

当前共 **113 个只读工具**，全部为查询能力，不含任何写操作。

| 类别 | 主要工具 |
|---|---|
| 项目与权限 | 项目列表、详情、授权级别、依赖项目、授权用户 |
| 工作流定义与 DAG | 定义列表/详情/版本、变量、视图树、节点列表、节点映射 |
| 工作流实例与执行记录 | 实例列表/详情、甘特图、实例变量、子流程、耗时 TopN、任务日志 |
| 任务定义与实例 | 任务定义列表/详情/版本、任务实例列表、状态统计 |
| 执行分析 | 状态统计、错误命令、待执行命令、队列状态、执行中工作流 |
| 数据质量 | 规则列表、执行结果分页、规则表单配置 |
| 告警 | 告警组、告警插件实例、名称校验 |
| 任务组与队列 | 任务组列表、组内排队任务、队列列表 |
| 审计与血缘 | 审计日志、血缘关系、上下游依赖任务 |
| 数据源与资源 | 数据源元数据、资源列表、资源下载、UDF |
| 其他 | Token、Worker 组、K8s 命名空间、UI 插件、动态任务类型、Azure Data Factory |

## 开发

```bash
pip install -r requirements-dev.txt
python -m pytest tests/ -q
```

## License

Apache License 2.0
