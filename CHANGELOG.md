# Changelog

All notable changes to the DolphinScheduler MCP Server will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Fixed
- 清除仓库中硬编码的 API 凭据与内网域名
- 修复命令行 `--api-url` / `--api-key` 被 `Config` 单例吞掉的问题
- 修复四个写工具缺少请求体的问题（三个数据源工具 + `create_projects_worker_group`）
- 让 `--log-level` 真正生效，并移除生成模块里绕过全局级别的日志设置
- 工具注册失败时快速失败，不再静默启动空工具服务
- 加载 `.env`，修复 `api_key` 置空时的 `TypeError`
- HTTP 请求增加 30 秒超时并复用共享 session
- 用可维护的跳过名单替代底层硬编码黑名单，并增加过期校验
- 统一各启动脚本的入口与参数传递，限定 pytest 只收集 `tests/`
- Docker 镜像改为非 root 运行并加入端口连通性健康检查
- 清理构建产物与过时的 `tools.py.bak`

## [0.1.0] - 2026-12-07

### Added
- Initial release of DolphinScheduler MCP Server
- Core MCP server implementation with DolphinScheduler API integration
- Connection management tools for dynamic configuration
- Project management tools (list projects, get project details)
- Workflow management tools (list, view, start, stop)
- Workflow instance management tools
- Task instance monitoring
- System status monitoring tools
- Resource management tools
- Documentation, examples, and tests
- Docker and Docker Compose support for containerized deployment 