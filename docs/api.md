# DolphinScheduler MCP 工具

工具由 DolphinScheduler 3.3.0 的 OpenAPI 规范生成，当前共 **135 个**，全部使用 snake_case 命名。重复实现、UI 辅助、低频和系统管理接口默认不注册，名单见 `src/dolphinscheduler_mcp/tools_generated/__init__.py` 的 `SKIP_TOOLS`。

## 查看完整清单

启动服务后由 MCP 客户端调用 `tools/list` 获取工具名、参数类型和说明；也可以用 MCP Inspector 查看：

```bash
npx @modelcontextprotocol/inspector python -m dolphinscheduler_mcp
```

每个工具的参数（名称、类型、中文描述、是否必填）都写在工具的 inputSchema 里，客户端会自动读取，因此这里不再逐个列举。

## 分类概览

| 类别 | 命名 / 说明 | 示例 |
|---|---|---|
| 查询分析 | `get_*` / `query_*` | `get_project_by_code`、`query_audit_log_list_paging` |
| 写操作 | `create_*` / `update_*` / `delete_*` / `write_*` | `create_projects`、`write_create_process_definition` |
| 实例与日志 | 工作流/任务实例、日志、命令 | `query_process_instance_list`、`query_task_log` |

完整的能力清单见 [README 的工具能力章节](../README.md#工具能力)。

## 命名约定

- 统一 snake_case，无连字符或数字编号。
- 早期工具用 `create_*` / `update_*` / `delete_*` 等动词前缀，从 OpenAPI 批量生成的写工具统一带 `write_*` 前缀。
- 重复实现、UI 辅助、低频和系统管理接口统一在 `src/dolphinscheduler_mcp/tools_generated/__init__.py` 的 `SKIP_TOOLS` 中关闭，保留核心分析链路。

## 工具源码

生成后的工具代码在 `src/dolphinscheduler_mcp/tools_generated/`，按 API 分组，共 22 个模块。

新增或修改接口时需要同时更新 `ds-restfuleapi-v1.json` 与该目录下的对应模块。目前生成脚本尚未纳入仓库，这一步仍需手工完成。
