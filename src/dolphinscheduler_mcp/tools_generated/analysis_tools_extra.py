"""Additional query tools for task definitions, audit logs, resources and projects."""

from typing import Dict

from fastmcp import FastMCP

from ..client import DolphinSchedulerClient
from ..fastmcp_compat import FastMCPTool


class QueryTaskDefinitionDetail(FastMCPTool):
    name = "query_task_definition_detail"
    description = "按编码查询任务定义详情"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "integer", "description": "项目编码"},
            "code": {"type": "integer", "description": "任务定义编码"},
        },
        "required": ["projectCode", "code"],
    }

    async def _run(self, projectCode, code) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "GET", f"/projects/{projectCode}/task-definition/{code}"
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class QueryTaskDefinitionListPaging(FastMCPTool):
    name = "query_task_definition_list_paging"
    description = "分页查询项目下的任务定义列表"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "integer", "description": "项目编码"},
            "searchTaskName": {"type": "string", "description": "任务名称搜索值"},
            "taskType": {"type": "string", "description": "任务类型"},
            "taskExecuteType": {"type": "string", "description": "任务执行类型"},
            "pageNo": {"type": "integer", "description": "页码"},
            "pageSize": {"type": "integer", "description": "每页条数"},
            "searchWorkflowName": {"type": "string", "description": "工作流名称搜索值"},
        },
        "required": ["projectCode", "pageNo", "pageSize"],
    }

    async def _run(
        self, projectCode, searchTaskName, taskType, taskExecuteType, pageNo, pageSize, searchWorkflowName
    ) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "GET",
                f"/projects/{projectCode}/task-definition",
                params={
                    "searchTaskName": searchTaskName,
                    "taskType": taskType,
                    "taskExecuteType": taskExecuteType,
                    "pageNo": pageNo,
                    "pageSize": pageSize,
                    "searchWorkflowName": searchWorkflowName,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class QueryTaskDefinitionVersions(FastMCPTool):
    name = "query_task_definition_versions"
    description = "分页查询任务定义的历史版本"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "integer", "description": "项目编码"},
            "code": {"type": "integer", "description": "任务定义编码"},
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
                f"/projects/{projectCode}/task-definition/{code}/versions",
                params={"pageNo": pageNo, "pageSize": pageSize},
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class GetTaskListByProcessDefinitionCode(FastMCPTool):
    name = "get_task_list_by_process_definition_code"
    description = "查询流程定义下的任务定义列表"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "integer", "description": "项目编码"},
            "processDefinitionCode": {"type": "integer", "description": "流程定义编码"},
        },
        "required": ["projectCode", "processDefinitionCode"],
    }

    async def _run(self, projectCode, processDefinitionCode) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "GET",
                f"/projects/{projectCode}/process-definition/query-task-definition-list",
                params={"processDefinitionCode": processDefinitionCode},
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class QueryAuditOperationTypeList(FastMCPTool):
    name = "query_audit_operation_type_list"
    description = "查询审计日志支持的操作类型列表"
    schema = {"type": "object", "properties": {}, "required": []}

    async def _run(self) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request("GET", "/projects/audit/audit-log-operation-type")
            return {"success": True, "data": response}
        finally:
            await client.close()


class QueryAuditModelTypeList(FastMCPTool):
    name = "query_audit_model_type_list"
    description = "查询审计日志支持的模型类型列表"
    schema = {"type": "object", "properties": {}, "required": []}

    async def _run(self) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request("GET", "/projects/audit/audit-log-model-type")
            return {"success": True, "data": response}
        finally:
            await client.close()


class QueryAuditLogListPaging(FastMCPTool):
    name = "query_audit_log_list_paging"
    description = "分页查询审计日志，支持按模型、操作、用户、时间筛选"
    schema = {
        "type": "object",
        "properties": {
            "pageNo": {"type": "integer", "description": "页码"},
            "pageSize": {"type": "integer", "description": "每页条数"},
            "modelTypes": {"type": "string", "description": "模型类型"},
            "operationTypes": {"type": "string", "description": "操作类型"},
            "startDate": {"type": "string", "description": "开始时间"},
            "endDate": {"type": "string", "description": "结束时间"},
            "userName": {"type": "string", "description": "用户名"},
            "modelName": {"type": "string", "description": "模型名称"},
            "objectTypes": {"type": "string", "description": "对象类型"},
            "objectName": {"type": "string", "description": "对象名称"},
        },
        "required": ["pageNo", "pageSize"],
    }

    async def _run(
        self, pageNo, pageSize, modelTypes, operationTypes, startDate, endDate, userName, modelName, objectTypes, objectName
    ) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "GET",
                "/projects/audit/audit-log-list",
                params={
                    "pageNo": pageNo,
                    "pageSize": pageSize,
                    "modelTypes": modelTypes,
                    "operationTypes": operationTypes,
                    "startDate": startDate,
                    "endDate": endDate,
                    "userName": userName,
                    "modelName": modelName,
                    "objectTypes": objectTypes,
                    "objectName": objectName,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class QueryResourceListPaging(FastMCPTool):
    name = "query_resource_list_paging"
    description = "分页查询资源中心文件列表"
    schema = {
        "type": "object",
        "properties": {
            "fullName": {"type": "string", "description": "资源完整路径"},
            "tenantCode": {"type": "string", "description": "租户编码"},
            "type": {"type": "string", "description": "资源类型"},
            "pageNo": {"type": "integer", "description": "页码"},
            "searchVal": {"type": "string", "description": "文件名搜索值"},
            "pageSize": {"type": "integer", "description": "每页条数"},
        },
        "required": ["fullName", "tenantCode", "type", "pageNo", "pageSize"],
    }

    async def _run(self, fullName, tenantCode, type, pageNo, searchVal, pageSize) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "GET",
                "/resources",
                params={
                    "fullName": fullName,
                    "tenantCode": tenantCode,
                    "type": type,
                    "pageNo": pageNo,
                    "searchVal": searchVal,
                    "pageSize": pageSize,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class QueryResourceByFileName(FastMCPTool):
    name = "query_resource_by_file_name"
    description = "按文件名查询资源"
    schema = {
        "type": "object",
        "properties": {
            "fileName": {"type": "string", "description": "文件名"},
            "tenantCode": {"type": "string", "description": "租户编码"},
            "type": {"type": "string", "description": "资源类型"},
        },
        "required": ["fileName", "tenantCode", "type"],
    }

    async def _run(self, fileName, tenantCode, type) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "GET",
                "/resources/query-file-name",
                params={"fileName": fileName, "tenantCode": tenantCode, "type": type},
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class QueryResourceList(FastMCPTool):
    name = "query_resource_list"
    description = "按类型和路径查询资源列表，不做分页"
    schema = {
        "type": "object",
        "properties": {
            "type": {"type": "string", "description": "资源类型"},
            "fullName": {"type": "string", "description": "资源完整路径"},
        },
        "required": ["type", "fullName"],
    }

    async def _run(self, type, fullName) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "GET", "/resources/list", params={"type": type, "fullName": fullName}
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class QueryResourceBaseDir(FastMCPTool):
    name = "query_resource_base_dir"
    description = "查询指定资源类型的根目录"
    schema = {
        "type": "object",
        "properties": {
            "type": {"type": "string", "description": "资源类型"},
        },
        "required": ["type"],
    }

    async def _run(self, type) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "GET", "/resources/base-dir", params={"type": type}
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class QueryUnauthorizedProject(FastMCPTool):
    name = "query_unauthorized_project"
    description = "查询指定用户未获授权的项目列表"
    schema = {
        "type": "object",
        "properties": {
            "userId": {"type": "integer", "description": "用户ID"},
        },
        "required": ["userId"],
    }

    async def _run(self, userId) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "GET", "/projects/unauth-project", params={"userId": userId}
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class QueryProjectWithAuthorizedLevelListPaging(FastMCPTool):
    name = "query_project_with_authorized_level_list_paging"
    description = "分页查询项目列表并附带用户的授权级别"
    schema = {
        "type": "object",
        "properties": {
            "userId": {"type": "integer", "description": "用户ID"},
            "searchVal": {"type": "string", "description": "项目名称搜索值"},
            "pageSize": {"type": "integer", "description": "每页条数"},
            "pageNo": {"type": "integer", "description": "页码"},
        },
        "required": ["userId", "pageSize", "pageNo"],
    }

    async def _run(self, userId, searchVal, pageSize, pageNo) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "GET",
                "/projects/project-with-authorized-level-list-paging",
                params={"userId": userId, "searchVal": searchVal, "pageSize": pageSize, "pageNo": pageNo},
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class QueryAllProjectListForDependent(FastMCPTool):
    name = "query_all_project_list_for_dependent"
    description = "查询全部项目列表，用于跨项目依赖分析"
    schema = {"type": "object", "properties": {}, "required": []}

    async def _run(self) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request("GET", "/projects/list-dependent")
            return {"success": True, "data": response}
        finally:
            await client.close()


class QueryAuthorizedProject(FastMCPTool):
    name = "query_authorized_project"
    description = "查询指定用户已获授权的项目列表"
    schema = {
        "type": "object",
        "properties": {
            "userId": {"type": "integer", "description": "用户ID"},
        },
        "required": ["userId"],
    }

    async def _run(self, userId) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "GET", "/projects/authed-project", params={"userId": userId}
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


def register_analysis_tools_extra(mcp: FastMCP) -> None:
    """Register the second batch of query tools."""
    QueryTaskDefinitionDetail.register(mcp)
    QueryTaskDefinitionListPaging.register(mcp)
    QueryTaskDefinitionVersions.register(mcp)
    GetTaskListByProcessDefinitionCode.register(mcp)
    QueryAuditOperationTypeList.register(mcp)
    QueryAuditModelTypeList.register(mcp)
    QueryAuditLogListPaging.register(mcp)
    QueryResourceListPaging.register(mcp)
    QueryResourceByFileName.register(mcp)
    QueryResourceList.register(mcp)
    QueryResourceBaseDir.register(mcp)
    QueryUnauthorizedProject.register(mcp)
    QueryProjectWithAuthorizedLevelListPaging.register(mcp)
    QueryAllProjectListForDependent.register(mcp)
    QueryAuthorizedProject.register(mcp)
