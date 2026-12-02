"""Query tools for workflow execution records and logs."""

from typing import Dict

from fastmcp import FastMCP

from ..client import DolphinSchedulerClient
from ..fastmcp_compat import FastMCPTool


class QueryProcessInstanceVariables(FastMCPTool):
    name = "query_process_instance_variables"
    description = "查询流程实例的变量视图"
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
                "GET", f"/projects/{projectCode}/process-instances/{id}/view-variables"
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class QueryProcessInstanceGantt(FastMCPTool):
    name = "query_process_instance_gantt"
    description = "查询流程实例的甘特图视图"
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
                "GET", f"/projects/{projectCode}/process-instances/{id}/view-gantt"
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class QueryTasksByProcessInstance(FastMCPTool):
    name = "query_tasks_by_process_instance"
    description = "查询流程实例下的全部任务实例"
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
                "GET", f"/projects/{projectCode}/process-instances/{id}/tasks"
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class QueryProcessInstancesByTrigger(FastMCPTool):
    name = "query_process_instances_by_trigger"
    description = "按 triggerCode 查询流程实例"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "integer", "description": "项目编码"},
            "triggerCode": {"type": "integer", "description": "触发器编码"},
        },
        "required": ["projectCode", "triggerCode"],
    }

    async def _run(self, projectCode, triggerCode) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "GET",
                f"/projects/{projectCode}/process-instances/trigger",
                params={"triggerCode": triggerCode},
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class QuerySubProcessInstanceByTask(FastMCPTool):
    name = "query_sub_process_instance_by_task"
    description = "按任务查询子流程实例"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "integer", "description": "项目编码"},
            "taskId": {"type": "integer", "description": "任务实例ID"},
            "taskCode": {"type": "integer", "description": "任务定义编码"},
        },
        "required": ["projectCode", "taskId", "taskCode"],
    }

    async def _run(self, projectCode, taskId, taskCode) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "GET",
                f"/projects/{projectCode}/process-instances/query-sub-by-parent",
                params={"taskId": taskId, "taskCode": taskCode},
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class QueryParentInstanceBySub(FastMCPTool):
    name = "query_parent_instance_by_sub"
    description = "按子流程实例查询父流程实例"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "integer", "description": "项目编码"},
            "subId": {"type": "integer", "description": "子流程实例ID"},
        },
        "required": ["projectCode", "subId"],
    }

    async def _run(self, projectCode, subId) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "GET",
                f"/projects/{projectCode}/process-instances/query-parent-by-sub",
                params={"subId": subId},
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class QueryDynamicSubWorkflowInstances(FastMCPTool):
    name = "query_dynamic_sub_workflow_instances"
    description = "查询动态子工作流实例"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "integer", "description": "项目编码"},
            "taskId": {"type": "integer", "description": "任务实例ID"},
        },
        "required": ["projectCode", "taskId"],
    }

    async def _run(self, projectCode, taskId) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "GET",
                f"/projects/{projectCode}/process-instances/query-dynamic-sub-workflows",
                params={"taskId": taskId},
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class QueryExecutingWorkflow(FastMCPTool):
    name = "query_executing_workflow"
    description = "按流程定义ID或实例ID查询正在执行的流程实例"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "integer", "description": "项目编码"},
            "id": {"type": "integer", "description": "流程定义ID"},
            "processInstanceId": {"type": "integer", "description": "流程实例ID"},
        },
        "required": ["projectCode", "id", "processInstanceId"],
    }

    async def _run(self, projectCode, id, processInstanceId) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "GET",
                f"/projects/{projectCode}/executors/query-executing-workflow",
                params={"id": id, "processInstanceId": processInstanceId},
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class QueryTaskLog(FastMCPTool):
    name = "query_task_log"
    description = "查询任务实例执行日志（指定项目）"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "integer", "description": "项目编码"},
            "taskInstanceId": {"type": "integer", "description": "任务实例ID"},
            "skipLineNum": {"type": "integer", "description": "跳过的行数"},
            "limit": {"type": "integer", "description": "读取的行数"},
        },
        "required": ["projectCode", "taskInstanceId", "skipLineNum", "limit"],
    }

    async def _run(self, projectCode, taskInstanceId, skipLineNum, limit) -> Dict:
        client = DolphinSchedulerClient()
        try:
            data = await client.request_raw(
                "GET",
                f"/log/{projectCode}/detail",
                params={
                    "taskInstanceId": taskInstanceId,
                    "skipLineNum": skipLineNum,
                    "limit": limit,
                },
            )
            return {"success": True, "data": data.decode("utf-8", errors="replace")}
        finally:
            await client.close()


class DownloadTaskLog(FastMCPTool):
    name = "download_task_log"
    description = "下载任务实例日志文件（指定项目）"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "integer", "description": "项目编码"},
            "taskInstanceId": {"type": "integer", "description": "任务实例ID"},
        },
        "required": ["projectCode", "taskInstanceId"],
    }

    async def _run(self, projectCode, taskInstanceId) -> Dict:
        client = DolphinSchedulerClient()
        try:
            data = await client.request_raw(
                "GET",
                f"/log/{projectCode}/download-log",
                params={"taskInstanceId": taskInstanceId},
            )
            return {"success": True, "data": data.decode("utf-8", errors="replace")}
        finally:
            await client.close()


class QueryTaskLogGlobal(FastMCPTool):
    name = "query_task_log_global"
    description = "查询任务实例执行日志（不限项目）"
    schema = {
        "type": "object",
        "properties": {
            "taskInstanceId": {"type": "integer", "description": "任务实例ID"},
            "skipLineNum": {"type": "integer", "description": "跳过的行数"},
            "limit": {"type": "integer", "description": "读取的行数"},
        },
        "required": ["taskInstanceId", "skipLineNum", "limit"],
    }

    async def _run(self, taskInstanceId, skipLineNum, limit) -> Dict:
        client = DolphinSchedulerClient()
        try:
            data = await client.request_raw(
                "GET",
                "/log/detail",
                params={
                    "taskInstanceId": taskInstanceId,
                    "skipLineNum": skipLineNum,
                    "limit": limit,
                },
            )
            return {"success": True, "data": data.decode("utf-8", errors="replace")}
        finally:
            await client.close()


class DownloadTaskLogGlobal(FastMCPTool):
    name = "download_task_log_global"
    description = "下载任务实例日志文件（不限项目）"
    schema = {
        "type": "object",
        "properties": {
            "taskInstanceId": {"type": "integer", "description": "任务实例ID"},
        },
        "required": ["taskInstanceId"],
    }

    async def _run(self, taskInstanceId) -> Dict:
        client = DolphinSchedulerClient()
        try:
            data = await client.request_raw(
                "GET", "/log/download-log", params={"taskInstanceId": taskInstanceId}
            )
            return {"success": True, "data": data.decode("utf-8", errors="replace")}
        finally:
            await client.close()


class CountQueueState(FastMCPTool):
    name = "count_queue_state"
    description = "统计各任务队列的状态数量"
    schema = {"type": "object", "properties": {}, "required": []}

    async def _run(self) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request("GET", "/projects/analysis/queue-count")
            return {"success": True, "data": response}
        finally:
            await client.close()


class ListErrorCommand(FastMCPTool):
    name = "list_error_command"
    description = "分页查询错误命令列表"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "integer", "description": "项目编码"},
            "pageNo": {"type": "integer", "description": "页码"},
            "pageSize": {"type": "integer", "description": "每页条数"},
            "searchVal": {"type": "string", "description": "搜索值"},
        },
        "required": ["pageNo", "pageSize"],
    }

    async def _run(self, projectCode, pageNo, pageSize, searchVal) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "GET",
                "/projects/analysis/listErrorCommand",
                params={
                    "projectCode": projectCode,
                    "pageNo": pageNo,
                    "pageSize": pageSize,
                    "searchVal": searchVal,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class ListCommand(FastMCPTool):
    name = "list_command"
    description = "分页查询待执行命令列表"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "integer", "description": "项目编码"},
            "pageNo": {"type": "integer", "description": "页码"},
            "pageSize": {"type": "integer", "description": "每页条数"},
            "searchVal": {"type": "string", "description": "搜索值"},
        },
        "required": ["pageNo", "pageSize"],
    }

    async def _run(self, projectCode, pageNo, pageSize, searchVal) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "GET",
                "/projects/analysis/listCommand",
                params={
                    "projectCode": projectCode,
                    "pageNo": pageNo,
                    "pageSize": pageSize,
                    "searchVal": searchVal,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class CountDefinitionByUser(FastMCPTool):
    name = "count_definition_by_user"
    description = "按用户统计流程定义数量"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "integer", "description": "项目编码"},
        },
        "required": [],
    }

    async def _run(self, projectCode) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "GET",
                "/projects/analysis/define-user-count",
                params={"projectCode": projectCode},
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class CountCommandState(FastMCPTool):
    name = "count_command_state"
    description = "统计命令各状态数量"
    schema = {"type": "object", "properties": {}, "required": []}

    async def _run(self) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request("GET", "/projects/analysis/command-state-count")
            return {"success": True, "data": response}
        finally:
            await client.close()


def register_execution_tools(mcp: FastMCP) -> None:
    """Register workflow execution and log query tools."""
    QueryProcessInstanceVariables.register(mcp)
    QueryProcessInstanceGantt.register(mcp)
    QueryTasksByProcessInstance.register(mcp)
    QueryProcessInstancesByTrigger.register(mcp)
    QuerySubProcessInstanceByTask.register(mcp)
    QueryParentInstanceBySub.register(mcp)
    QueryDynamicSubWorkflowInstances.register(mcp)
    QueryExecutingWorkflow.register(mcp)
    QueryTaskLog.register(mcp)
    DownloadTaskLog.register(mcp)
    QueryTaskLogGlobal.register(mcp)
    DownloadTaskLogGlobal.register(mcp)
    CountQueueState.register(mcp)
    ListErrorCommand.register(mcp)
    ListCommand.register(mcp)
    CountDefinitionByUser.register(mcp)
    CountCommandState.register(mcp)
