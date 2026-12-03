# 安装指南

## 环境要求

- Python >= 3.11
- 一个可访问的 DolphinScheduler 实例（API 对应 3.3.0）
- （可选）Docker 和 Docker Compose

## 安装

项目尚未发布到 PyPI，支持两种方式。

### 方式一：从 GitHub 直接安装

```bash
pip install git+https://github.com/melody3240/dolphinscheduler-mcp-server.git
```

### 方式二：克隆后本地安装

```bash
git clone https://github.com/melody3240/dolphinscheduler-mcp-server.git
cd dolphinscheduler-mcp-server
python -m venv .venv
```

Linux/macOS：
```bash
source .venv/bin/activate
pip install -e .
```

Windows：
```powershell
.\.venv\Scripts\Activate.ps1
pip install -e .
```

## 配置

创建 `.env` 文件（或设置环境变量）：

```
DOLPHINSCHEDULER_API_URL=http://your-dolphinscheduler-server:12345/dolphinscheduler
DOLPHINSCHEDULER_API_KEY=your_api_key
```

## 运行

### stdio（本地 MCP 客户端）

```bash
dolphinscheduler-mcp-server
```

### HTTP（远程客户端）

```bash
dolphinscheduler-mcp-server --transport http --host 0.0.0.0 --port 8089
```

访问地址：`http://localhost:8089/mcp`

## Docker

```bash
docker compose up --build -d
docker compose logs -f
docker compose down
```

## 验证安装

```bash
dolphinscheduler-mcp-server --help
```

或用 MCP Inspector 测试（stdio 模式）：

```bash
npx @modelcontextprotocol/inspector python -m dolphinscheduler_mcp
```
