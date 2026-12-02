"""Query tools for project-level analysis in DolphinScheduler."""

from typing import Dict

from fastmcp import FastMCP

from ..client import DolphinSchedulerClient
from ..fastmcp_compat import FastMCPTool


class QueryProjectListPaging(FastMCPTool):
    name = "query_project_list_paging"
    description = "分页查询项目列表，用于按名称搜索项目"
    schema = {
        "type": "object",
        "properties": {
            "searchVal": {"type": "string", "description": "项目名称搜索值"},
            "pageSize": {"type": "integer", "description": "每页条数"},
            "pageNo": {"type": "integer", "description": "页码"},
        },
        "required": ["pageSize", "pageNo"],
    }

    async def _run(self, searchVal, pageSize, pageNo) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "GET",
                "/projects",
                params={"searchVal": searchVal, "pageSize": pageSize, "pageNo": pageNo},
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class QueryProcessDefinitionListPaging(FastMCPTool):
    name = "query_process_definition_list_paging"
    description = "分页查询项目下的流程定义列表"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "integer", "description": "项目编码"},
            "searchVal": {"type": "string", "description": "流程名称搜索值"},
            "otherParamsJson": {"type": "string", "description": "其他查询参数JSON"},
            "userId": {"type": "integer", "description": "用户ID"},
            "pageNo": {"type": "integer", "description": "页码"},
            "pageSize": {"type": "integer", "description": "每页条数"},
        },
        "required": ["projectCode", "pageNo", "pageSize"],
    }

    async def _run(self, projectCode, searchVal, otherParamsJson, userId, pageNo, pageSize) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "GET",
                f"/projects/{projectCode}/process-definition",
                params={
                    "searchVal": searchVal,
                    "otherParamsJson": otherParamsJson,
                    "userId": userId,
                    "pageNo": pageNo,
                    "pageSize": pageSize,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class QueryProcessDefinitionByCode(FastMCPTool):
    name = "query_process_definition_by_code"
    description = "按编码查询流程定义详情"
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
                "GET", f"/projects/{projectCode}/process-definition/{code}"
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class QueryAllProcessDefinitionByProjectCode(FastMCPTool):
    name = "query_all_process_definitions_by_project"
    description = "查询项目下全部流程定义，不做分页，适合项目整体分析"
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
                "GET", f"/projects/{projectCode}/process-definition/all"
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class QueryProcessInstanceList(FastMCPTool):
    name = "query_process_instance_list"
    description = "分页查询流程实例，支持按流程、状态、时间、执行人筛选"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "integer", "description": "项目编码"},
            "processDefineCode": {"type": "integer", "description": "流程定义编码"},
            "searchVal": {"type": "string", "description": "搜索值"},
            "executorName": {"type": "string", "description": "执行人名称"},
            "stateType": {"type": "string", "description": "运行状态类型"},
            "host": {"type": "string", "description": "运行主机IP"},
            "startDate": {"type": "string", "description": "开始时间"},
            "endDate": {"type": "string", "description": "结束时间"},
            "otherParamsJson": {"type": "string", "description": "其他查询参数JSON"},
            "pageNo": {"type": "integer", "description": "页码"},
            "pageSize": {"type": "integer", "description": "每页条数"},
        },
        "required": ["projectCode", "pageNo", "pageSize"],
    }

    async def _run(
        self,
        projectCode,
        processDefineCode,
        searchVal,
        executorName,
        stateType,
        host,
        startDate,
        endDate,
        otherParamsJson,
        pageNo,
        pageSize,
    ) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "GET",
                f"/projects/{projectCode}/process-instances",
                params={
                    "processDefineCode": processDefineCode,
                    "searchVal": searchVal,
                    "executorName": executorName,
                    "stateType": stateType,
                    "host": host,
                    "startDate": startDate,
                    "endDate": endDate,
                    "otherParamsJson": otherParamsJson,
                    "pageNo": pageNo,
                    "pageSize": pageSize,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class QueryProcessInstanceById(FastMCPTool):
    name = "query_process_instance_by_id"
    description = "按ID查询流程实例详情"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "integer", "description": "项目编码"},
            "id": {"type": "integer", "description": "流程实例ID"},
        },
        "required": ["projectCode", "id"],
    }

    async def _run(self, projectCode, id) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "GET", f"/projects/{projectCode}/process-instances/{id}"
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class QueryTopNLongestRunningProcessInstance(FastMCPTool):
    name = "query_top_n_longest_running_process_instances"
    description = "查询耗时最长的N个流程实例，用于分析慢流程"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "integer", "description": "项目编码"},
            "size": {"type": "integer", "description": "返回的实例数量"},
            "startTime": {"type": "string", "description": "统计起始时间"},
            "endTime": {"type": "string", "description": "统计结束时间"},
        },
        "required": ["projectCode", "size", "startTime", "endTime"],
    }

    async def _run(self, projectCode, size, startTime, endTime) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "GET",
                f"/projects/{projectCode}/process-instances/top-n",
                params={"size": size, "startTime": startTime, "endTime": endTime},
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class QueryTaskListPaging(FastMCPTool):
    name = "query_task_instance_list"
    description = "分页查询任务实例，支持按流程实例、任务名、状态、时间筛选"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "integer", "description": "项目编码"},
            "processInstanceId": {"type": "integer", "description": "流程实例ID"},
            "processInstanceName": {"type": "string", "description": "流程实例名称"},
            "processDefinitionName": {"type": "string", "description": "流程定义名称"},
            "searchVal": {"type": "string", "description": "搜索值"},
            "taskName": {"type": "string", "description": "任务实例名称"},
            "taskCode": {"type": "integer", "description": "任务编码"},
            "executorName": {"type": "string", "description": "执行人名称"},
            "stateType": {"type": "string", "description": "运行状态类型"},
            "host": {"type": "string", "description": "运行主机IP"},
            "startDate": {"type": "string", "description": "开始时间"},
            "endDate": {"type": "string", "description": "结束时间"},
            "taskExecuteType": {"type": "string", "description": "任务执行类型"},
            "pageNo": {"type": "integer", "description": "页码"},
            "pageSize": {"type": "integer", "description": "每页条数"},
        },
        "required": ["projectCode", "pageNo", "pageSize"],
    }

    async def _run(
        self,
        projectCode,
        processInstanceId,
        processInstanceName,
        processDefinitionName,
        searchVal,
        taskName,
        taskCode,
        executorName,
        stateType,
        host,
        startDate,
        endDate,
        taskExecuteType,
        pageNo,
        pageSize,
    ) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "GET",
                f"/projects/{projectCode}/task-instances",
                params={
                    "processInstanceId": processInstanceId,
                    "processInstanceName": processInstanceName,
                    "processDefinitionName": processDefinitionName,
                    "searchVal": searchVal,
                    "taskName": taskName,
                    "taskCode": taskCode,
                    "executorName": executorName,
                    "stateType": stateType,
                    "host": host,
                    "startDate": startDate,
                    "endDate": endDate,
                    "taskExecuteType": taskExecuteType,
                    "pageNo": pageNo,
                    "pageSize": pageSize,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class GetTaskInstanceStateCount(FastMCPTool):
    name = "get_task_instance_state_count"
    description = "统计任务实例各状态数量，可按项目和时间范围过滤"
    schema = {
        "type": "object",
        "properties": {
            "startDate": {"type": "string", "description": "统计起始时间"},
            "endDate": {"type": "string", "description": "统计结束时间"},
            "projectCode": {"type": "integer", "description": "项目编码"},
        },
        "required": [],
    }

    async def _run(self, startDate, endDate, projectCode) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "GET",
                "/projects/analysis/task-state-count",
                params={"startDate": startDate, "endDate": endDate, "projectCode": projectCode},
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class GetWorkflowInstanceStateCount(FastMCPTool):
    name = "get_workflow_instance_state_count"
    description = "统计流程实例各状态数量，可按项目和时间范围过滤"
    schema = {
        "type": "object",
        "properties": {
            "startDate": {"type": "string", "description": "统计起始时间"},
            "endDate": {"type": "string", "description": "统计结束时间"},
            "projectCode": {"type": "integer", "description": "项目编码"},
        },
        "required": [],
    }

    async def _run(self, startDate, endDate, projectCode) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "GET",
                "/projects/analysis/process-state-count",
                params={"startDate": startDate, "endDate": endDate, "projectCode": projectCode},
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class QueryScheduleListPaging(FastMCPTool):
    name = "query_schedule_list_paging"
    description = (
        "分页查询某流程定义下的定时调度配置。processDefinitionCode 必填："
        "DolphinScheduler 的 /schedules 接口在缺少该参数时返回 10080，容易被误判成权限问题。"
    )
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "integer", "description": "项目编码"},
            "processDefinitionCode": {
                "type": "integer",
                "description": "流程定义编码，必填；取自 query_process_definition_list_paging 返回的 code",
            },
            "searchVal": {"type": "string", "description": "按名称搜索，可选"},
            "pageNo": {"type": "integer", "description": "页码"},
            "pageSize": {"type": "integer", "description": "每页条数"},
        },
        "required": ["projectCode", "processDefinitionCode", "pageNo", "pageSize"],
    }

    async def _run(self, projectCode, processDefinitionCode, searchVal, pageNo, pageSize) -> Dict:
        if not processDefinitionCode:
            return {
                "success": False,
                "error": (
                    "processDefinitionCode 必填。DolphinScheduler 在缺少该参数时返回 "
                    "code=10080（query schedule list paging error），并非权限问题；"
                    "请先用 query_process_definition_list_paging 取流程定义 code。"
                ),
            }
        client = DolphinSchedulerClient()
        try:
            params = {
                "processDefinitionCode": processDefinitionCode,
                "pageNo": pageNo,
                "pageSize": pageSize,
            }
            if searchVal:
                params["searchVal"] = searchVal
            response = await client.request(
                "GET",
                f"/projects/{projectCode}/schedules",
                params=params,
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


def register_analysis_tools(mcp: FastMCP) -> None:
    """Register all project-analysis query tools."""
    QueryProjectListPaging.register(mcp)
    QueryProcessDefinitionListPaging.register(mcp)
    QueryProcessDefinitionByCode.register(mcp)
    QueryAllProcessDefinitionByProjectCode.register(mcp)
    QueryProcessInstanceList.register(mcp)
    QueryProcessInstanceById.register(mcp)
    QueryTopNLongestRunningProcessInstance.register(mcp)
    QueryTaskListPaging.register(mcp)
    GetTaskInstanceStateCount.register(mcp)
    GetWorkflowInstanceStateCount.register(mcp)
    QueryScheduleListPaging.register(mcp)
