"""Query tools for data quality, alert configuration, task groups and queues."""

from typing import Dict

from fastmcp import FastMCP

from ..client import DolphinSchedulerClient
from ..fastmcp_compat import FastMCPTool


class QueryRuleList(FastMCPTool):
    name = "query_data_quality_rule_list"
    description = "查询全部数据质量规则列表"
    schema = {"type": "object", "properties": {}, "required": []}

    async def _run(self) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request("GET", "/data-quality/ruleList")
            return {"success": True, "data": response}
        finally:
            await client.close()


class QueryRuleListPaging(FastMCPTool):
    name = "query_data_quality_rule_list_paging"
    description = "分页查询数据质量规则，支持按类型、时间、关键字筛选"
    schema = {
        "type": "object",
        "properties": {
            "searchVal": {"type": "string", "description": "搜索值"},
            "ruleType": {"type": "integer", "description": "规则类型"},
            "startDate": {"type": "string", "description": "开始时间"},
            "endDate": {"type": "string", "description": "结束时间"},
            "pageNo": {"type": "integer", "description": "页码"},
            "pageSize": {"type": "integer", "description": "每页条数"},
        },
        "required": ["pageNo", "pageSize"],
    }

    async def _run(self, searchVal, ruleType, startDate, endDate, pageNo, pageSize) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "GET",
                "/data-quality/rule/page",
                params={
                    "searchVal": searchVal,
                    "ruleType": ruleType,
                    "startDate": startDate,
                    "endDate": endDate,
                    "pageNo": pageNo,
                    "pageSize": pageSize,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class QueryExecuteResultListPaging(FastMCPTool):
    name = "query_data_quality_result_list_paging"
    description = "分页查询数据质量执行结果，用于分析规则通过/失败情况"
    schema = {
        "type": "object",
        "properties": {
            "searchVal": {"type": "string", "description": "搜索值"},
            "ruleType": {"type": "integer", "description": "规则类型"},
            "state": {"type": "integer", "description": "执行状态"},
            "startDate": {"type": "string", "description": "开始时间"},
            "endDate": {"type": "string", "description": "结束时间"},
            "pageNo": {"type": "integer", "description": "页码"},
            "pageSize": {"type": "integer", "description": "每页条数"},
        },
        "required": ["pageNo", "pageSize"],
    }

    async def _run(self, searchVal, ruleType, state, startDate, endDate, pageNo, pageSize) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "GET",
                "/data-quality/result/page",
                params={
                    "searchVal": searchVal,
                    "ruleType": ruleType,
                    "state": state,
                    "startDate": startDate,
                    "endDate": endDate,
                    "pageNo": pageNo,
                    "pageSize": pageSize,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class GetRuleFormCreateJson(FastMCPTool):
    name = "get_data_quality_rule_form_create_json"
    description = "按规则ID查询数据质量规则表单配置"
    schema = {
        "type": "object",
        "properties": {
            "ruleId": {"type": "integer", "description": "规则ID"},
        },
        "required": ["ruleId"],
    }

    async def _run(self, ruleId) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "GET",
                "/data-quality/getRuleFormCreateJson",
                params={"ruleId": ruleId},
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class GetDatasourceOptionsById(FastMCPTool):
    name = "get_data_quality_datasource_options"
    description = "按数据源ID查询数据质量可用的表/字段选项"
    schema = {
        "type": "object",
        "properties": {
            "datasourceId": {"type": "integer", "description": "数据源ID"},
        },
        "required": ["datasourceId"],
    }

    async def _run(self, datasourceId) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "GET",
                "/data-quality/getDatasourceOptionsById",
                params={"datasourceId": datasourceId},
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class GetAlertPluginInstance(FastMCPTool):
    name = "get_alert_plugin_instance"
    description = "按ID查询告警插件实例详情"
    schema = {
        "type": "object",
        "properties": {
            "id": {"type": "integer", "description": "告警插件实例ID"},
        },
        "required": ["id"],
    }

    async def _run(self, id) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request("GET", f"/alert-plugin-instances/{id}")
            return {"success": True, "data": response}
        finally:
            await client.close()


class QueryAlertPluginInstanceListPaging(FastMCPTool):
    name = "query_alert_plugin_instance_list_paging"
    description = "分页查询告警插件实例列表"
    schema = {
        "type": "object",
        "properties": {
            "searchVal": {"type": "string", "description": "搜索值"},
            "pageNo": {"type": "integer", "description": "页码"},
            "pageSize": {"type": "integer", "description": "每页条数"},
        },
        "required": ["pageNo", "pageSize"],
    }

    async def _run(self, searchVal, pageNo, pageSize) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "GET",
                "/alert-plugin-instances",
                params={"searchVal": searchVal, "pageNo": pageNo, "pageSize": pageSize},
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class QueryAlertPluginInstanceList(FastMCPTool):
    name = "query_alert_plugin_instance_list"
    description = "查询全部告警插件实例列表"
    schema = {"type": "object", "properties": {}, "required": []}

    async def _run(self) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request("GET", "/alert-plugin-instances/list")
            return {"success": True, "data": response}
        finally:
            await client.close()


class VerifyAlertInstanceName(FastMCPTool):
    name = "verify_alert_instance_name"
    description = "校验告警插件实例名称是否存在"
    schema = {
        "type": "object",
        "properties": {
            "alertInstanceName": {"type": "string", "description": "告警实例名称"},
        },
        "required": ["alertInstanceName"],
    }

    async def _run(self, alertInstanceName) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "GET",
                "/alert-plugin-instances/verify-name",
                params={"alertInstanceName": alertInstanceName},
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class QueryAlertGroupListPaging(FastMCPTool):
    name = "query_alert_group_list_paging"
    description = "分页查询告警组列表"
    schema = {
        "type": "object",
        "properties": {
            "searchVal": {"type": "string", "description": "搜索值"},
            "pageNo": {"type": "integer", "description": "页码"},
            "pageSize": {"type": "integer", "description": "每页条数"},
        },
        "required": ["pageNo", "pageSize"],
    }

    async def _run(self, searchVal, pageNo, pageSize) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "GET",
                "/alert-groups",
                params={"searchVal": searchVal, "pageNo": pageNo, "pageSize": pageSize},
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class VerifyAlertGroupName(FastMCPTool):
    name = "verify_alert_group_name"
    description = "校验告警组名称是否存在"
    schema = {
        "type": "object",
        "properties": {
            "groupName": {"type": "string", "description": "告警组名称"},
        },
        "required": ["groupName"],
    }

    async def _run(self, groupName) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "GET", "/alert-groups/verify-name", params={"groupName": groupName}
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class ListNormalAlertGroups(FastMCPTool):
    name = "list_normal_alert_groups"
    description = "查询正常状态的告警组列表"
    schema = {"type": "object", "properties": {}, "required": []}

    async def _run(self) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request("GET", "/alert-groups/normal-list")
            return {"success": True, "data": response}
        finally:
            await client.close()


class ListAlertGroups(FastMCPTool):
    name = "list_alert_groups"
    description = "查询全部告警组列表"
    schema = {"type": "object", "properties": {}, "required": []}

    async def _run(self) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request("GET", "/alert-groups/list")
            return {"success": True, "data": response}
        finally:
            await client.close()


class QueryTaskGroupByStatus(FastMCPTool):
    name = "query_task_group_by_status"
    description = "按状态分页查询任务组"
    schema = {
        "type": "object",
        "properties": {
            "pageNo": {"type": "integer", "description": "页码"},
            "status": {"type": "integer", "description": "任务组状态"},
            "pageSize": {"type": "integer", "description": "每页条数"},
        },
        "required": ["pageNo", "status", "pageSize"],
    }

    async def _run(self, pageNo, status, pageSize) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "GET",
                "/task-group/query-list-by-status",
                params={"pageNo": pageNo, "status": status, "pageSize": pageSize},
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class QueryTaskGroupByProject(FastMCPTool):
    name = "query_task_group_by_project"
    description = "按项目分页查询任务组"
    schema = {
        "type": "object",
        "properties": {
            "pageNo": {"type": "integer", "description": "页码"},
            "projectCode": {"type": "string", "description": "项目编码"},
            "pageSize": {"type": "integer", "description": "每页条数"},
        },
        "required": ["pageNo", "projectCode", "pageSize"],
    }

    async def _run(self, pageNo, projectCode, pageSize) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "GET",
                "/task-group/query-list-by-projectCode",
                params={"pageNo": pageNo, "projectCode": projectCode, "pageSize": pageSize},
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class QueryTaskGroupQueuesByGroupId(FastMCPTool):
    name = "query_task_group_queues_by_group_id"
    description = "分页查询任务组内排队任务，用于分析执行排队情况"
    schema = {
        "type": "object",
        "properties": {
            "groupId": {"type": "integer", "description": "任务组ID"},
            "taskInstanceName": {"type": "string", "description": "任务实例名称"},
            "processInstanceName": {"type": "string", "description": "流程实例名称"},
            "status": {"type": "integer", "description": "状态"},
            "pageNo": {"type": "integer", "description": "页码"},
            "pageSize": {"type": "integer", "description": "每页条数"},
        },
        "required": ["pageNo", "pageSize"],
    }

    async def _run(self, groupId, taskInstanceName, processInstanceName, status, pageNo, pageSize) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "GET",
                "/task-group/query-list-by-group-id",
                params={
                    "groupId": groupId,
                    "taskInstanceName": taskInstanceName,
                    "processInstanceName": processInstanceName,
                    "status": status,
                    "pageNo": pageNo,
                    "pageSize": pageSize,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class QueryAllTaskGroup(FastMCPTool):
    name = "query_all_task_group"
    description = "分页查询全部任务组"
    schema = {
        "type": "object",
        "properties": {
            "name": {"type": "string", "description": "任务组名称"},
            "status": {"type": "integer", "description": "任务组状态"},
            "pageNo": {"type": "integer", "description": "页码"},
            "pageSize": {"type": "integer", "description": "每页条数"},
        },
        "required": ["pageNo", "pageSize"],
    }

    async def _run(self, name, status, pageNo, pageSize) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "GET",
                "/task-group/list-paging",
                params={
                    "name": name,
                    "status": status,
                    "pageNo": pageNo,
                    "pageSize": pageSize,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class QueryQueueListPaging(FastMCPTool):
    name = "query_queue_list_paging"
    description = "分页查询任务队列"
    schema = {
        "type": "object",
        "properties": {
            "pageNo": {"type": "integer", "description": "页码"},
            "searchVal": {"type": "string", "description": "搜索值"},
            "pageSize": {"type": "integer", "description": "每页条数"},
        },
        "required": ["pageNo", "pageSize"],
    }

    async def _run(self, pageNo, searchVal, pageSize) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "GET",
                "/queues",
                params={"pageNo": pageNo, "searchVal": searchVal, "pageSize": pageSize},
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class QueryQueueList(FastMCPTool):
    name = "query_queue_list"
    description = "查询全部任务队列列表"
    schema = {"type": "object", "properties": {}, "required": []}

    async def _run(self) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request("GET", "/queues/list")
            return {"success": True, "data": response}
        finally:
            await client.close()


def register_ops_tools(mcp: FastMCP) -> None:
    """Register data quality, alert, task group and queue query tools."""
    QueryRuleList.register(mcp)
    QueryRuleListPaging.register(mcp)
    QueryExecuteResultListPaging.register(mcp)
    GetRuleFormCreateJson.register(mcp)
    GetDatasourceOptionsById.register(mcp)
    GetAlertPluginInstance.register(mcp)
    QueryAlertPluginInstanceListPaging.register(mcp)
    QueryAlertPluginInstanceList.register(mcp)
    VerifyAlertInstanceName.register(mcp)
    QueryAlertGroupListPaging.register(mcp)
    VerifyAlertGroupName.register(mcp)
    ListNormalAlertGroups.register(mcp)
    ListAlertGroups.register(mcp)
    QueryTaskGroupByStatus.register(mcp)
    QueryTaskGroupByProject.register(mcp)
    QueryTaskGroupQueuesByGroupId.register(mcp)
    QueryAllTaskGroup.register(mcp)
    QueryQueueListPaging.register(mcp)
    QueryQueueList.register(mcp)
