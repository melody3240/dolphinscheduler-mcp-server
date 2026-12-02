"""Query tools for workflow DAG structure and definition variables."""

from typing import Dict

from fastmcp import FastMCP

from ..client import DolphinSchedulerClient
from ..fastmcp_compat import FastMCPTool


class QueryProcessDefinitionVariables(FastMCPTool):
    name = "query_process_definition_variables"
    description = "查询流程定义变量视图"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "integer", "description": "项目编码"},
            "code": {"type": "integer", "description": "流程定义编码"},
        },
        "required": ["projectCode", "code"],
    }

    async def _run(self, projectCode, code) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "GET", f"/projects/{projectCode}/process-definition/{code}/view-variables"
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class QueryProcessDefinitionViewTree(FastMCPTool):
    name = "query_process_definition_view_tree"
    description = "查询流程定义 DAG 视图树"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "integer", "description": "项目编码"},
            "code": {"type": "integer", "description": "流程定义编码"},
            "limit": {"type": "integer", "description": "返回节点数量上限"},
        },
        "required": ["projectCode", "code", "limit"],
    }

    async def _run(self, projectCode, code, limit) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "GET",
                f"/projects/{projectCode}/process-definition/{code}/view-tree",
                params={"limit": limit},
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class QueryProcessDefinitionVersions(FastMCPTool):
    name = "query_process_definition_versions"
    description = "分页查询流程定义历史版本"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "integer", "description": "项目编码"},
            "code": {"type": "integer", "description": "流程定义编码"},
            "pageNo": {"type": "integer", "description": "页码"},
            "pageSize": {"type": "integer", "description": "每页条数"},
        },
        "required": ["projectCode", "code", "pageNo", "pageSize"],
    }

    async def _run(self, projectCode, code, pageNo, pageSize) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "GET",
                f"/projects/{projectCode}/process-definition/{code}/versions",
                params={"pageNo": pageNo, "pageSize": pageSize},
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class GetNodeListByDefinitionCode(FastMCPTool):
    name = "get_node_list_by_definition_code"
    description = "查询流程定义的节点列表"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "integer", "description": "项目编码"},
            "code": {"type": "integer", "description": "流程定义编码"},
        },
        "required": ["projectCode", "code"],
    }

    async def _run(self, projectCode, code) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "GET", f"/projects/{projectCode}/process-definition/{code}/tasks"
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class GetNodeListMapByDefinitionCodes(FastMCPTool):
    name = "get_node_list_map_by_definition_codes"
    description = "批量查询多个流程定义的节点映射"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "integer", "description": "项目编码"},
            "codes": {"type": "string", "description": "逗号分隔的流程定义编码"},
        },
        "required": ["projectCode", "codes"],
    }

    async def _run(self, projectCode, codes) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "GET",
                f"/projects/{projectCode}/process-definition/batch-query-tasks",
                params={"codes": codes},
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class QueryProcessDefinitionSimpleList(FastMCPTool):
    name = "query_process_definition_simple_list"
    description = "查询流程定义简易列表"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "integer", "description": "项目编码"},
        },
        "required": ["projectCode"],
    }

    async def _run(self, projectCode) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "GET", f"/projects/{projectCode}/process-definition/simple-list"
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class QueryProcessDefinitionByName(FastMCPTool):
    name = "query_process_definition_by_name"
    description = "按名称查询流程定义"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "integer", "description": "项目编码"},
            "name": {"type": "string", "description": "流程定义名称"},
        },
        "required": ["projectCode", "name"],
    }

    async def _run(self, projectCode, name) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "GET",
                f"/projects/{projectCode}/process-definition/query-by-name",
                params={"name": name},
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class QueryProcessDefinitionList(FastMCPTool):
    name = "query_process_definition_list"
    description = "查询项目下流程定义列表（不分页）"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "integer", "description": "项目编码"},
        },
        "required": ["projectCode"],
    }

    async def _run(self, projectCode) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "GET", f"/projects/{projectCode}/process-definition/list"
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


def register_dag_tools(mcp: FastMCP) -> None:
    """Register DAG structure and definition variable query tools."""
    QueryProcessDefinitionVariables.register(mcp)
    QueryProcessDefinitionViewTree.register(mcp)
    QueryProcessDefinitionVersions.register(mcp)
    GetNodeListByDefinitionCode.register(mcp)
    GetNodeListMapByDefinitionCodes.register(mcp)
    QueryProcessDefinitionSimpleList.register(mcp)
    QueryProcessDefinitionByName.register(mcp)
    QueryProcessDefinitionList.register(mcp)
