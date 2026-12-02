"""Auto-generated write operation tools from OpenAPI specification."""

import json
from typing import Dict

from fastmcp import FastMCP

from ..client import DolphinSchedulerClient
from ..fastmcp_compat import FastMCPTool


class WriteCreateNamespace(FastMCPTool):
    name = "write_create_namespace"
    description = "createK8sNamespace"
    schema = {
        "type": "object",
        "properties": {
            "namespace": {"type": "string", "description": "命名空间"},
            "clusterCode": {"type": "integer", "description": "集群代码"},
        },
        "required": ["namespace", "clusterCode"],
    }

    async def _run(self, namespace, clusterCode) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/k8s-namespace",
                params={
                    "namespace": namespace,
                    "clusterCode": clusterCode,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteVerifyNamespace(FastMCPTool):
    name = "write_verify_namespace"
    description = "verifyNamespaceK8s"
    schema = {
        "type": "object",
        "properties": {
            "namespace": {"type": "string", "description": "命名空间"},
            "clusterCode": {"type": "integer", "description": "集群代码"},
        },
        "required": ["namespace", "clusterCode"],
    }

    async def _run(self, namespace, clusterCode) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/k8s-namespace/verify",
                params={
                    "namespace": namespace,
                    "clusterCode": clusterCode,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteDelNamespaceById(FastMCPTool):
    name = "write_del_namespace_by_id"
    description = "delNamespaceById"
    schema = {
        "type": "object",
        "properties": {
            "id": {"type": "integer", "description": "k8s命名空间ID"},
        },
        "required": ["id"],
    }

    async def _run(self, id) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/k8s-namespace/delete",
                params={
                    "id": id,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteAssignWorkerGroups(FastMCPTool):
    name = "write_assign_worker_groups"
    description = "assignWorkerGroups"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "string", "description": "路径参数 projectCode"},
            "body": {"type": "string", "description": "请求体 JSON 字符串"},
        },
        "required": ["projectCode", "body"],
    }

    async def _run(self, projectCode, body) -> Dict:
        client = DolphinSchedulerClient()
        try:
            body_data = json.loads(body) if body else None
            response = await client.request(
                "POST",
                f"/projects/{projectCode}/worker-group",
                json_data=body_data,
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteSaveWorkerGroup(FastMCPTool):
    name = "write_save_worker_group"
    description = "saveWorkerGroup"
    schema = {
        "type": "object",
        "properties": {
            "id": {"type": "integer", "description": "Worker Server分组ID"},
            "name": {"type": "string", "description": "Worker分组名称"},
            "addrList": {"type": "string", "description": "worker地址列表"},
            "description": {"type": "string", "description": "WORKER_DESC"},
            "otherParamsJson": {"type": "string", "description": "WORKER_PARAMS_JSON"},
        },
        "required": ["name", "addrList"],
    }

    async def _run(self, id, name, addrList, description, otherParamsJson) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/worker-groups",
                params={
                    "id": id,
                    "name": name,
                    "addrList": addrList,
                    "description": description,
                    "otherParamsJson": otherParamsJson,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteDeleteWorkerGroupById(FastMCPTool):
    name = "write_delete_worker_group_by_id"
    description = "deleteWorkerGroupById"
    schema = {
        "type": "object",
        "properties": {
            "id": {"type": "string", "description": "路径参数 id"},
        },
        "required": ["id"],
    }

    async def _run(self, id) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "DELETE",
                f"/worker-groups/{id}",
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteEnableProjectPreference(FastMCPTool):
    name = "write_enable_project_preference"
    description = "enableProjectPreference"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "string", "description": "路径参数 projectCode"},
            "state": {"type": "string", "description": "the state of the project preference"},
        },
        "required": ["projectCode", "state"],
    }

    async def _run(self, projectCode, state) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/projects/{projectCode}/project-preference",
                params={
                    "state": state,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteUpdateProjectPreference(FastMCPTool):
    name = "write_update_project_preference"
    description = "updateProjectPreference"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "string", "description": "路径参数 projectCode"},
            "projectPreferences": {"type": "string", "description": "project preferences"},
        },
        "required": ["projectCode", "projectPreferences"],
    }

    async def _run(self, projectCode, projectPreferences) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "PUT",
                f"/projects/{projectCode}/project-preference",
                params={
                    "projectPreferences": projectPreferences,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteUpdateTaskDefinition(FastMCPTool):
    name = "write_update_task_definition"
    description = "update"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "string", "description": "路径参数 projectCode"},
            "code": {"type": "string", "description": "路径参数 code"},
            "taskDefinitionJsonObj": {"type": "string", "description": "任务定义JSON"},
        },
        "required": ["projectCode", "code", "taskDefinitionJsonObj"],
    }

    async def _run(self, projectCode, code, taskDefinitionJsonObj) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "PUT",
                f"/projects/{projectCode}/task-definition/{code}",
                params={
                    "taskDefinitionJsonObj": taskDefinitionJsonObj,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteDeleteTaskDefinitionByCode(FastMCPTool):
    name = "write_delete_task_definition_by_code"
    description = "deleteTaskDefinition"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "string", "description": "路径参数 projectCode"},
            "code": {"type": "string", "description": "路径参数 code"},
        },
        "required": ["projectCode", "code"],
    }

    async def _run(self, projectCode, code) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "DELETE",
                f"/projects/{projectCode}/task-definition/{code}",
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteUpdateTaskWithUpstream(FastMCPTool):
    name = "write_update_task_with_upstream"
    description = "updateWithUpstream"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "string", "description": "路径参数 projectCode"},
            "code": {"type": "string", "description": "路径参数 code"},
            "taskDefinitionJsonObj": {"type": "string", "description": "任务定义JSON"},
            "upstreamCodes": {"type": "string", "description": "上游代码列表"},
        },
        "required": ["projectCode", "code", "taskDefinitionJsonObj"],
    }

    async def _run(self, projectCode, code, taskDefinitionJsonObj, upstreamCodes) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "PUT",
                f"/projects/{projectCode}/task-definition/{code}/with-upstream",
                params={
                    "taskDefinitionJsonObj": taskDefinitionJsonObj,
                    "upstreamCodes": upstreamCodes,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteCreateTaskDefinition(FastMCPTool):
    name = "write_create_task_definition"
    description = "save"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "string", "description": "路径参数 projectCode"},
            "taskDefinitionJson": {"type": "string", "description": "任务定义JSON"},
        },
        "required": ["projectCode", "taskDefinitionJson"],
    }

    async def _run(self, projectCode, taskDefinitionJson) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/projects/{projectCode}/task-definition",
                params={
                    "taskDefinitionJson": taskDefinitionJson,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteReleaseTaskDefinition(FastMCPTool):
    name = "write_release_task_definition"
    description = "releaseTaskDefinition"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "string", "description": "路径参数 projectCode"},
            "code": {"type": "string", "description": "路径参数 code"},
            "releaseState": {"type": "string", "description": "发布流程定义"},
        },
        "required": ["projectCode", "code", "releaseState"],
    }

    async def _run(self, projectCode, code, releaseState) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/projects/{projectCode}/task-definition/{code}/release",
                params={
                    "releaseState": releaseState,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteCreateTaskBindsWorkFlow(FastMCPTool):
    name = "write_create_task_binds_work_flow"
    description = "saveSingle"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "string", "description": "路径参数 projectCode"},
            "processDefinitionCode": {"type": "integer", "description": "流程定义编码"},
            "taskDefinitionJsonObj": {"type": "string", "description": "任务定义JSON"},
            "upstreamCodes": {"type": "string", "description": "上游代码列表"},
        },
        "required": ["projectCode", "processDefinitionCode", "taskDefinitionJsonObj"],
    }

    async def _run(self, projectCode, processDefinitionCode, taskDefinitionJsonObj, upstreamCodes) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/projects/{projectCode}/task-definition/save-single",
                params={
                    "processDefinitionCode": processDefinitionCode,
                    "taskDefinitionJsonObj": taskDefinitionJsonObj,
                    "upstreamCodes": upstreamCodes,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteDeleteTaskDefinitionVersion(FastMCPTool):
    name = "write_delete_task_definition_version"
    description = "deleteVersion"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "string", "description": "路径参数 projectCode"},
            "code": {"type": "string", "description": "路径参数 code"},
            "version": {"type": "string", "description": "路径参数 version"},
        },
        "required": ["projectCode", "code", "version"],
    }

    async def _run(self, projectCode, code, version) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "DELETE",
                f"/projects/{projectCode}/task-definition/{code}/versions/{version}",
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteStopTask(FastMCPTool):
    name = "write_stop_task"
    description = "stop"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "string", "description": "路径参数 projectCode"},
            "id": {"type": "string", "description": "路径参数 id"},
        },
        "required": ["projectCode", "id"],
    }

    async def _run(self, projectCode, id) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/projects/{projectCode}/task-instances/{id}/stop",
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteTaskSavePoint(FastMCPTool):
    name = "write_task_save_point"
    description = "savepoint"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "string", "description": "路径参数 projectCode"},
            "id": {"type": "string", "description": "路径参数 id"},
        },
        "required": ["projectCode", "id"],
    }

    async def _run(self, projectCode, id) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/projects/{projectCode}/task-instances/{id}/savepoint",
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteForceTaskSuccess(FastMCPTool):
    name = "write_force_task_success"
    description = "force-success"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "string", "description": "路径参数 projectCode"},
            "id": {"type": "string", "description": "路径参数 id"},
        },
        "required": ["projectCode", "id"],
    }

    async def _run(self, projectCode, id) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/projects/{projectCode}/task-instances/{id}/force-success",
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteRemoveTaskInstanceCache(FastMCPTool):
    name = "write_remove_task_instance_cache"
    description = "remove-task-instance-cache"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "string", "description": "路径参数 projectCode"},
            "id": {"type": "string", "description": "路径参数 id"},
        },
        "required": ["projectCode", "id"],
    }

    async def _run(self, projectCode, id) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "DELETE",
                f"/projects/{projectCode}/task-instances/{id}/remove-cache",
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteUpdateTaskGroup(FastMCPTool):
    name = "write_update_task_group"
    description = "update"
    schema = {
        "type": "object",
        "properties": {
            "id": {"type": "integer", "description": "任务组ID"},
            "name": {"type": "string", "description": "任务组名称"},
            "description": {"type": "string", "description": "任务组描述"},
            "groupSize": {"type": "integer", "description": "任务组大小"},
        },
        "required": ["id", "name", "description", "groupSize"],
    }

    async def _run(self, id, name, description, groupSize) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/task-group/update",
                params={
                    "id": id,
                    "name": name,
                    "description": description,
                    "groupSize": groupSize,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteStartTaskGroup(FastMCPTool):
    name = "write_start_task_group"
    description = "startTaskGroup"
    schema = {
        "type": "object",
        "properties": {
            "id": {"type": "integer", "description": "任务组ID"},
        },
        "required": ["id"],
    }

    async def _run(self, id) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/task-group/start-task-group",
                params={
                    "id": id,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteModifyPriority(FastMCPTool):
    name = "write_modify_priority"
    description = "modifyPriority"
    schema = {
        "type": "object",
        "properties": {
            "queueId": {"type": "integer", "description": "任务组队列ID"},
            "priority": {"type": "integer", "description": "任务队列优先级"},
        },
        "required": ["queueId", "priority"],
    }

    async def _run(self, queueId, priority) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/task-group/modifyPriority",
                params={
                    "queueId": queueId,
                    "priority": priority,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteForceStart(FastMCPTool):
    name = "write_force_start"
    description = "forceStart"
    schema = {
        "type": "object",
        "properties": {
            "queueId": {"type": "integer", "description": "任务组队列ID"},
        },
        "required": ["queueId"],
    }

    async def _run(self, queueId) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/task-group/forceStart",
                params={
                    "queueId": queueId,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteCreateTaskGroup(FastMCPTool):
    name = "write_create_task_group"
    description = "create"
    schema = {
        "type": "object",
        "properties": {
            "name": {"type": "string", "description": "NAME"},
            "projectCode": {"type": "integer", "description": "项目Code"},
            "description": {"type": "string", "description": "任务组描述"},
            "groupSize": {"type": "integer", "description": "任务组大小"},
        },
        "required": ["name", "description", "groupSize"],
    }

    async def _run(self, name, projectCode, description, groupSize) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/task-group/create",
                params={
                    "name": name,
                    "projectCode": projectCode,
                    "description": description,
                    "groupSize": groupSize,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteCloseTaskGroup(FastMCPTool):
    name = "write_close_task_group"
    description = "closeTaskGroup"
    schema = {
        "type": "object",
        "properties": {
            "id": {"type": "integer", "description": "ID"},
        },
        "required": ["id"],
    }

    async def _run(self, id) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/task-group/close-task-group",
                params={
                    "id": id,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteAddFavTask(FastMCPTool):
    name = "write_add_fav_task"
    description = "addTaskType"
    schema = {
        "type": "object",
        "properties": {
            "taskType": {"type": "string", "description": "路径参数 taskType"},
        },
        "required": ["taskType"],
    }

    async def _run(self, taskType) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/favourite/{taskType}",
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteDeleteFavTask(FastMCPTool):
    name = "write_delete_fav_task"
    description = "deleteTaskType"
    schema = {
        "type": "object",
        "properties": {
            "taskType": {"type": "string", "description": "路径参数 taskType"},
        },
        "required": ["taskType"],
    }

    async def _run(self, taskType) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "DELETE",
                f"/favourite/{taskType}",
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteUpdateAlertPluginInstanceById(FastMCPTool):
    name = "write_update_alert_plugin_instance_by_id"
    description = "updateAlertPluginInstance"
    schema = {
        "type": "object",
        "properties": {
            "id": {"type": "string", "description": "路径参数 id"},
            "instanceName": {"type": "string", "description": "告警插件实例名称"},
            "warningType": {"type": "string", "description": ""},
            "pluginInstanceParams": {"type": "string", "description": "告警插件实例参数"},
        },
        "required": ["id", "instanceName", "warningType", "pluginInstanceParams"],
    }

    async def _run(self, id, instanceName, warningType, pluginInstanceParams) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "PUT",
                f"/alert-plugin-instances/{id}",
                params={
                    "instanceName": instanceName,
                    "warningType": warningType,
                    "pluginInstanceParams": pluginInstanceParams,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteDeleteAlertPluginInstance(FastMCPTool):
    name = "write_delete_alert_plugin_instance"
    description = "deleteAlertPluginInstance"
    schema = {
        "type": "object",
        "properties": {
            "id": {"type": "string", "description": "路径参数 id"},
        },
        "required": ["id"],
    }

    async def _run(self, id) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "DELETE",
                f"/alert-plugin-instances/{id}",
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteCreateAlertPluginInstance(FastMCPTool):
    name = "write_create_alert_plugin_instance"
    description = "createAlertPluginInstance"
    schema = {
        "type": "object",
        "properties": {
            "pluginDefineId": {"type": "integer", "description": "告警插件定义ID"},
            "instanceName": {"type": "string", "description": "告警插件实例名称"},
            "instanceType": {"type": "string", "description": ""},
            "warningType": {"type": "string", "description": ""},
            "pluginInstanceParams": {"type": "string", "description": "告警插件实例参数"},
        },
        "required": ["pluginDefineId", "instanceName", "instanceType", "warningType", "pluginInstanceParams"],
    }

    async def _run(self, pluginDefineId, instanceName, instanceType, warningType, pluginInstanceParams) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/alert-plugin-instances",
                params={
                    "pluginDefineId": pluginDefineId,
                    "instanceName": instanceName,
                    "instanceType": instanceType,
                    "warningType": warningType,
                    "pluginInstanceParams": pluginInstanceParams,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteTestSendAlertPluginInstance(FastMCPTool):
    name = "write_test_send_alert_plugin_instance"
    description = "testSendAlertPluginInstance"
    schema = {
        "type": "object",
        "properties": {
            "pluginDefineId": {"type": "integer", "description": "告警插件定义ID"},
            "pluginInstanceParams": {"type": "string", "description": "告警插件实例参数"},
        },
        "required": ["pluginDefineId", "pluginInstanceParams"],
    }

    async def _run(self, pluginDefineId, pluginInstanceParams) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/alert-plugin-instances/test-send",
                params={
                    "pluginDefineId": pluginDefineId,
                    "pluginInstanceParams": pluginInstanceParams,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteUpdateAlertGroupById(FastMCPTool):
    name = "write_update_alert_group_by_id"
    description = "updateAlertGroup"
    schema = {
        "type": "object",
        "properties": {
            "id": {"type": "string", "description": "路径参数 id"},
            "groupName": {"type": "string", "description": "组名称"},
            "description": {"type": "string", "description": "备注(描述)"},
            "alertInstanceIds": {"type": "string", "description": "告警实例ID列表(字符串格式，多个告警实例ID以\",\"分割)"},
        },
        "required": ["id", "groupName", "alertInstanceIds"],
    }

    async def _run(self, id, groupName, description, alertInstanceIds) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "PUT",
                f"/alert-groups/{id}",
                params={
                    "groupName": groupName,
                    "description": description,
                    "alertInstanceIds": alertInstanceIds,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteDeleteAlertGroupById(FastMCPTool):
    name = "write_delete_alert_group_by_id"
    description = "delAlertGroupById"
    schema = {
        "type": "object",
        "properties": {
            "id": {"type": "string", "description": "路径参数 id"},
        },
        "required": ["id"],
    }

    async def _run(self, id) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "DELETE",
                f"/alert-groups/{id}",
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteCreateAlertGroup(FastMCPTool):
    name = "write_create_alert_group"
    description = "createAlertGroup"
    schema = {
        "type": "object",
        "properties": {
            "groupName": {"type": "string", "description": "组名称"},
            "description": {"type": "string", "description": "备注(描述)"},
            "alertInstanceIds": {"type": "string", "description": "alertInstanceIds"},
        },
        "required": ["groupName", "alertInstanceIds"],
    }

    async def _run(self, groupName, description, alertInstanceIds) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/alert-groups",
                params={
                    "groupName": groupName,
                    "description": description,
                    "alertInstanceIds": alertInstanceIds,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteQueryAlertGroupById(FastMCPTool):
    name = "write_query_alert_group_by_id"
    description = "queryAlertGroupById"
    schema = {
        "type": "object",
        "properties": {
            "id": {"type": "integer", "description": "告警组ID"},
        },
        "required": ["id"],
    }

    async def _run(self, id) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/alert-groups/query",
                params={
                    "id": id,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteUpdateSchedule(FastMCPTool):
    name = "write_update_schedule"
    description = "updateSchedule"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "string", "description": "路径参数 projectCode"},
            "id": {"type": "string", "description": "路径参数 id"},
            "schedule": {"type": "string", "description": "定时"},
            "warningType": {"type": "string", "description": "发送策略"},
            "warningGroupId": {"type": "integer", "description": "发送组ID"},
            "failureStrategy": {"type": "string", "description": "失败策略"},
            "workerGroup": {"type": "string", "description": "worker群组"},
            "tenantCode": {"type": "string", "description": "操作系统租户"},
            "environmentCode": {"type": "integer", "description": "环境代码"},
            "processInstancePriority": {"type": "string", "description": "流程实例优先级"},
        },
        "required": ["projectCode", "id", "schedule"],
    }

    async def _run(self, projectCode, id, schedule, warningType, warningGroupId, failureStrategy, workerGroup, tenantCode, environmentCode, processInstancePriority) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "PUT",
                f"/projects/{projectCode}/schedules/{id}",
                params={
                    "schedule": schedule,
                    "warningType": warningType,
                    "warningGroupId": warningGroupId,
                    "failureStrategy": failureStrategy,
                    "workerGroup": workerGroup,
                    "tenantCode": tenantCode,
                    "environmentCode": environmentCode,
                    "processInstancePriority": processInstancePriority,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteDeleteScheduleById(FastMCPTool):
    name = "write_delete_schedule_by_id"
    description = "deleteScheduleById"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "string", "description": "路径参数 projectCode"},
            "id": {"type": "string", "description": "路径参数 id"},
        },
        "required": ["projectCode", "id"],
    }

    async def _run(self, projectCode, id) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "DELETE",
                f"/projects/{projectCode}/schedules/{id}",
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteUpdateScheduleByProcessDefinitionCode(FastMCPTool):
    name = "write_update_schedule_by_process_definition_code"
    description = "updateScheduleByProcessDefinitionCode"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "string", "description": "路径参数 projectCode"},
            "code": {"type": "string", "description": "路径参数 code"},
            "schedule": {"type": "string", "description": "定时"},
            "warningType": {"type": "string", "description": "发送策略"},
            "warningGroupId": {"type": "integer", "description": "发送组ID"},
            "failureStrategy": {"type": "string", "description": "失败策略"},
            "workerGroup": {"type": "string", "description": "worker群组"},
            "tenantCode": {"type": "string", "description": "操作系统租户"},
            "environmentCode": {"type": "integer", "description": "环境代码"},
            "processInstancePriority": {"type": "string", "description": "流程实例优先级"},
        },
        "required": ["projectCode", "code", "schedule"],
    }

    async def _run(self, projectCode, code, schedule, warningType, warningGroupId, failureStrategy, workerGroup, tenantCode, environmentCode, processInstancePriority) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "PUT",
                f"/projects/{projectCode}/schedules/update/{code}",
                params={
                    "schedule": schedule,
                    "warningType": warningType,
                    "warningGroupId": warningGroupId,
                    "failureStrategy": failureStrategy,
                    "workerGroup": workerGroup,
                    "tenantCode": tenantCode,
                    "environmentCode": environmentCode,
                    "processInstancePriority": processInstancePriority,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteCreateSchedule(FastMCPTool):
    name = "write_create_schedule"
    description = "createSchedule"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "string", "description": "路径参数 projectCode"},
            "processDefinitionCode": {"type": "integer", "description": "流程定义编码"},
            "schedule": {"type": "string", "description": "定时"},
            "warningType": {"type": "string", "description": "发送策略"},
            "warningGroupId": {"type": "integer", "description": "发送组ID"},
            "failureStrategy": {"type": "string", "description": "失败策略"},
            "workerGroup": {"type": "string", "description": "worker群组"},
            "tenantCode": {"type": "string", "description": "操作系统租户"},
            "environmentCode": {"type": "integer", "description": "环境代码"},
            "processInstancePriority": {"type": "string", "description": "流程实例优先级"},
        },
        "required": ["projectCode", "processDefinitionCode", "schedule"],
    }

    async def _run(self, projectCode, processDefinitionCode, schedule, warningType, warningGroupId, failureStrategy, workerGroup, tenantCode, environmentCode, processInstancePriority) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/projects/{projectCode}/schedules",
                params={
                    "processDefinitionCode": processDefinitionCode,
                    "schedule": schedule,
                    "warningType": warningType,
                    "warningGroupId": warningGroupId,
                    "failureStrategy": failureStrategy,
                    "workerGroup": workerGroup,
                    "tenantCode": tenantCode,
                    "environmentCode": environmentCode,
                    "processInstancePriority": processInstancePriority,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WritePublishScheduleOnline(FastMCPTool):
    name = "write_publish_schedule_online"
    description = "online"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "string", "description": "路径参数 projectCode"},
            "id": {"type": "string", "description": "路径参数 id"},
        },
        "required": ["projectCode", "id"],
    }

    async def _run(self, projectCode, id) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/projects/{projectCode}/schedules/{id}/online",
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteOfflineSchedule(FastMCPTool):
    name = "write_offline_schedule"
    description = "offline"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "string", "description": "路径参数 projectCode"},
            "id": {"type": "string", "description": "路径参数 id"},
        },
        "required": ["projectCode", "id"],
    }

    async def _run(self, projectCode, id) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/projects/{projectCode}/schedules/{id}/offline",
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WritePreviewSchedule(FastMCPTool):
    name = "write_preview_schedule"
    description = "previewSchedule"
    schema = {
        "type": "object",
        "properties": {
            "schedule": {"type": "string", "description": "定时"},
        },
        "required": ["schedule"],
    }

    async def _run(self, schedule) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/projects/{projectCode}/schedules/preview",
                params={
                    "schedule": schedule,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteQueryScheduleList(FastMCPTool):
    name = "write_query_schedule_list"
    description = "queryScheduleList"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "string", "description": "路径参数 projectCode"},
        },
        "required": ["projectCode"],
    }

    async def _run(self, projectCode) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/projects/{projectCode}/schedules/list",
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteCreateProcessTaskRelation(FastMCPTool):
    name = "write_create_process_task_relation"
    description = "save"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "string", "description": "路径参数 projectCode"},
            "processDefinitionCode": {"type": "integer", "description": "流程定义编码"},
            "preTaskCode": {"type": "integer", "description": "PRE_TASK_CODE"},
            "postTaskCode": {"type": "integer", "description": "POST_TASK_CODE"},
        },
        "required": ["projectCode", "processDefinitionCode", "preTaskCode", "postTaskCode"],
    }

    async def _run(self, projectCode, processDefinitionCode, preTaskCode, postTaskCode) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/projects/{projectCode}/process-task-relation",
                params={
                    "processDefinitionCode": processDefinitionCode,
                    "preTaskCode": preTaskCode,
                    "postTaskCode": postTaskCode,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteDeleteUpstreamRelation(FastMCPTool):
    name = "write_delete_upstream_relation"
    description = "deleteUpstreamRelation"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "string", "description": "路径参数 projectCode"},
            "taskCode": {"type": "string", "description": "路径参数 taskCode"},
            "preTaskCodes": {"type": "string", "description": "PRE_TASK_CODES"},
        },
        "required": ["projectCode", "taskCode", "preTaskCodes"],
    }

    async def _run(self, projectCode, taskCode, preTaskCodes) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "DELETE",
                f"/projects/{projectCode}/process-task-relation/{taskCode}/upstream",
                params={
                    "preTaskCodes": preTaskCodes,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteDeleteDownstreamRelation(FastMCPTool):
    name = "write_delete_downstream_relation"
    description = "deleteDownstreamRelation"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "string", "description": "路径参数 projectCode"},
            "taskCode": {"type": "string", "description": "路径参数 taskCode"},
            "postTaskCodes": {"type": "string", "description": "POST_TASK_CODES"},
        },
        "required": ["projectCode", "taskCode", "postTaskCodes"],
    }

    async def _run(self, projectCode, taskCode, postTaskCodes) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "DELETE",
                f"/projects/{projectCode}/process-task-relation/{taskCode}/downstream",
                params={
                    "postTaskCodes": postTaskCodes,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteDeleteTaskProcessRelation(FastMCPTool):
    name = "write_delete_task_process_relation"
    description = "deleteRelation"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "string", "description": "路径参数 projectCode"},
            "taskCode": {"type": "string", "description": "路径参数 taskCode"},
            "processDefinitionCode": {"type": "integer", "description": "流程定义编码"},
        },
        "required": ["projectCode", "taskCode", "processDefinitionCode"],
    }

    async def _run(self, projectCode, taskCode, processDefinitionCode) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "DELETE",
                f"/projects/{projectCode}/process-task-relation/{taskCode}",
                params={
                    "processDefinitionCode": processDefinitionCode,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteDeleteEdge(FastMCPTool):
    name = "write_delete_edge"
    description = "deleteEdge"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "string", "description": "路径参数 projectCode"},
            "processDefinitionCode": {"type": "string", "description": "路径参数 processDefinitionCode"},
            "preTaskCode": {"type": "string", "description": "路径参数 preTaskCode"},
            "postTaskCode": {"type": "string", "description": "路径参数 postTaskCode"},
        },
        "required": ["projectCode", "processDefinitionCode", "preTaskCode", "postTaskCode"],
    }

    async def _run(self, projectCode, processDefinitionCode, preTaskCode, postTaskCode) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "DELETE",
                f"/projects/{projectCode}/process-task-relation/{processDefinitionCode}/{preTaskCode}/{postTaskCode}",
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteVerifyTaskCanDelete(FastMCPTool):
    name = "write_verify_task_can_delete"
    description = "verifyTaskCanDelete"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "string", "description": "路径参数 projectCode"},
            "processDefinitionCode": {"type": "integer", "description": "流程定义编码"},
            "taskCode": {"type": "integer", "description": "任务定义代码"},
        },
        "required": ["projectCode", "processDefinitionCode", "taskCode"],
    }

    async def _run(self, projectCode, processDefinitionCode, taskCode) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/projects/{projectCode}/lineages/tasks/verify-delete",
                params={
                    "processDefinitionCode": processDefinitionCode,
                    "taskCode": taskCode,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteUpdateDataSource(FastMCPTool):
    name = "write_update_data_source"
    description = "updateDataSource"
    schema = {
        "type": "object",
        "properties": {
            "id": {"type": "string", "description": "路径参数 id"},
            "body": {"type": "string", "description": "请求体 JSON 字符串"},
        },
        "required": ["id", "body"],
    }

    async def _run(self, id, body) -> Dict:
        client = DolphinSchedulerClient()
        try:
            body_data = json.loads(body) if body else None
            response = await client.request(
                "PUT",
                f"/datasources/{id}",
                json_data=body_data,
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteDeleteDataSource(FastMCPTool):
    name = "write_delete_data_source"
    description = "deleteDataSource"
    schema = {
        "type": "object",
        "properties": {
            "id": {"type": "string", "description": "路径参数 id"},
        },
        "required": ["id"],
    }

    async def _run(self, id) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "DELETE",
                f"/datasources/{id}",
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteCreateDataSource(FastMCPTool):
    name = "write_create_data_source"
    description = "createDataSource"
    schema = {
        "type": "object",
        "properties": {
            "body": {"type": "string", "description": "请求体 JSON 字符串"},
        },
        "required": ["body"],
    }

    async def _run(self, body) -> Dict:
        client = DolphinSchedulerClient()
        try:
            body_data = json.loads(body) if body else None
            response = await client.request(
                "POST",
                f"/datasources",
                json_data=body_data,
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteConnectDataSource(FastMCPTool):
    name = "write_connect_data_source"
    description = "connectDataSource"
    schema = {
        "type": "object",
        "properties": {
            "body": {"type": "string", "description": "请求体 JSON 字符串"},
        },
        "required": ["body"],
    }

    async def _run(self, body) -> Dict:
        client = DolphinSchedulerClient()
        try:
            body_data = json.loads(body) if body else None
            response = await client.request(
                "POST",
                f"/datasources/connect",
                json_data=body_data,
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteUpdateProcessDefinition(FastMCPTool):
    name = "write_update_process_definition"
    description = "update"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "string", "description": "路径参数 projectCode"},
            "code": {"type": "string", "description": "路径参数 code"},
            "name": {"type": "string", "description": "流程定义名称"},
            "description": {"type": "string", "description": "流程定义描述信息"},
            "globalParams": {"type": "string", "description": ""},
            "locations": {"type": "string", "description": "流程定义节点坐标位置信息(json格式)"},
            "timeout": {"type": "integer", "description": ""},
            "taskRelationJson": {"type": "string", "description": ""},
            "taskDefinitionJson": {"type": "string", "description": ""},
            "executionType": {"type": "string", "description": ""},
            "releaseState": {"type": "string", "description": "发布流程定义"},
        },
        "required": ["projectCode", "code", "name", "locations", "taskRelationJson", "taskDefinitionJson"],
    }

    async def _run(self, projectCode, code, name, description, globalParams, locations, timeout, taskRelationJson, taskDefinitionJson, executionType, releaseState) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "PUT",
                f"/projects/{projectCode}/process-definition/{code}",
                params={
                    "name": name,
                    "description": description,
                    "globalParams": globalParams,
                    "locations": locations,
                    "timeout": timeout,
                    "taskRelationJson": taskRelationJson,
                    "taskDefinitionJson": taskDefinitionJson,
                    "executionType": executionType,
                    "releaseState": releaseState,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteDeleteProcessDefinitionByCode(FastMCPTool):
    name = "write_delete_process_definition_by_code"
    description = "deleteByCode"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "string", "description": "路径参数 projectCode"},
            "code": {"type": "string", "description": "路径参数 code"},
        },
        "required": ["projectCode", "code"],
    }

    async def _run(self, projectCode, code) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "DELETE",
                f"/projects/{projectCode}/process-definition/{code}",
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteCreateProcessDefinition(FastMCPTool):
    name = "write_create_process_definition"
    description = "createProcessDefinition"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "string", "description": "路径参数 projectCode"},
            "name": {"type": "string", "description": "流程定义名称"},
            "description": {"type": "string", "description": "流程定义描述信息"},
            "globalParams": {"type": "string", "description": ""},
            "locations": {"type": "string", "description": "流程定义节点坐标位置信息(json格式)"},
            "timeout": {"type": "integer", "description": ""},
            "taskRelationJson": {"type": "string", "description": ""},
            "taskDefinitionJson": {"type": "string", "description": ""},
            "otherParamsJson": {"type": "string", "description": "OTHER_PARAMS_JSON"},
            "executionType": {"type": "string", "description": ""},
        },
        "required": ["projectCode", "name", "locations", "taskRelationJson", "taskDefinitionJson"],
    }

    async def _run(self, projectCode, name, description, globalParams, locations, timeout, taskRelationJson, taskDefinitionJson, otherParamsJson, executionType) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/projects/{projectCode}/process-definition",
                params={
                    "name": name,
                    "description": description,
                    "globalParams": globalParams,
                    "locations": locations,
                    "timeout": timeout,
                    "taskRelationJson": taskRelationJson,
                    "taskDefinitionJson": taskDefinitionJson,
                    "otherParamsJson": otherParamsJson,
                    "executionType": executionType,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteReleaseProcessDefinition(FastMCPTool):
    name = "write_release_process_definition"
    description = "release"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "string", "description": "路径参数 projectCode"},
            "code": {"type": "string", "description": "路径参数 code"},
            "releaseState": {"type": "string", "description": "PROCESS_DEFINITION_RELEASE"},
        },
        "required": ["projectCode", "code", "releaseState"],
    }

    async def _run(self, projectCode, code, releaseState) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/projects/{projectCode}/process-definition/{code}/release",
                params={
                    "releaseState": releaseState,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteImportProcessDefinition(FastMCPTool):
    name = "write_import_process_definition"
    description = "importProcessDefinition"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "string", "description": "路径参数 projectCode"},
            "body": {"type": "string", "description": "请求体 JSON 字符串"},
        },
        "required": ["projectCode", "body"],
    }

    async def _run(self, projectCode, body) -> Dict:
        client = DolphinSchedulerClient()
        try:
            body_data = json.loads(body) if body else None
            response = await client.request(
                "POST",
                f"/projects/{projectCode}/process-definition/import",
                json_data=body_data,
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteMoveProcessDefinition(FastMCPTool):
    name = "write_move_process_definition"
    description = "batchMoveByCodes"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "string", "description": "路径参数 projectCode"},
            "codes": {"type": "string", "description": "PROCESS_DEFINITION_CODES"},
            "targetProjectCode": {"type": "integer", "description": "TARGET_PROJECT_CODE"},
        },
        "required": ["projectCode", "codes", "targetProjectCode"],
    }

    async def _run(self, projectCode, codes, targetProjectCode) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/projects/{projectCode}/process-definition/batch-move",
                params={
                    "codes": codes,
                    "targetProjectCode": targetProjectCode,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteBatchExportProcessDefinitionByCodes(FastMCPTool):
    name = "write_batch_export_process_definition_by_codes"
    description = "batchExportByCodes"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "string", "description": "路径参数 projectCode"},
            "codes": {"type": "string", "description": "流程定义编码"},
        },
        "required": ["projectCode", "codes"],
    }

    async def _run(self, projectCode, codes) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/projects/{projectCode}/process-definition/batch-export",
                params={
                    "codes": codes,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteBatchDeleteProcessDefinitionByCodes(FastMCPTool):
    name = "write_batch_delete_process_definition_by_codes"
    description = "batchDeleteByCodes"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "string", "description": "路径参数 projectCode"},
            "codes": {"type": "string", "description": "流程定义编码"},
        },
        "required": ["projectCode", "codes"],
    }

    async def _run(self, projectCode, codes) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/projects/{projectCode}/process-definition/batch-delete",
                params={
                    "codes": codes,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteCopyProcessDefinition(FastMCPTool):
    name = "write_copy_process_definition"
    description = "batchCopyByCodes"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "string", "description": "路径参数 projectCode"},
            "codes": {"type": "string", "description": "PROCESS_DEFINITION_CODES"},
            "targetProjectCode": {"type": "integer", "description": "TARGET_PROJECT_CODE"},
        },
        "required": ["projectCode", "codes", "targetProjectCode"],
    }

    async def _run(self, projectCode, codes, targetProjectCode) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/projects/{projectCode}/process-definition/batch-copy",
                params={
                    "codes": codes,
                    "targetProjectCode": targetProjectCode,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteDeleteProcessDefinitionVersion(FastMCPTool):
    name = "write_delete_process_definition_version"
    description = "deleteVersion"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "string", "description": "路径参数 projectCode"},
            "code": {"type": "string", "description": "路径参数 code"},
            "version": {"type": "string", "description": "路径参数 version"},
        },
        "required": ["projectCode", "code", "version"],
    }

    async def _run(self, projectCode, code, version) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "DELETE",
                f"/projects/{projectCode}/process-definition/{code}/versions/{version}",
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteUpdateProcessInstance(FastMCPTool):
    name = "write_update_process_instance"
    description = "updateProcessInstance"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "string", "description": "路径参数 projectCode"},
            "id": {"type": "string", "description": "路径参数 id"},
            "taskRelationJson": {"type": "string", "description": "TASK_RELATION_JSON"},
            "taskDefinitionJson": {"type": "string", "description": "任务定义JSON"},
            "scheduleTime": {"type": "string", "description": "定时时间,空字符串表示当前天"},
            "syncDefine": {"type": "boolean", "description": "更新流程实例的信息是否同步到流程定义"},
            "globalParams": {"type": "string", "description": "PROCESS_GLOBAL_PARAMS"},
            "locations": {"type": "string", "description": "流程实例节点坐标位置信息(json格式)"},
            "timeout": {"type": "integer", "description": "PROCESS_TIMEOUT"},
        },
        "required": ["projectCode", "id", "taskRelationJson", "taskDefinitionJson", "syncDefine"],
    }

    async def _run(self, projectCode, id, taskRelationJson, taskDefinitionJson, scheduleTime, syncDefine, globalParams, locations, timeout) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "PUT",
                f"/projects/{projectCode}/process-instances/{id}",
                params={
                    "taskRelationJson": taskRelationJson,
                    "taskDefinitionJson": taskDefinitionJson,
                    "scheduleTime": scheduleTime,
                    "syncDefine": syncDefine,
                    "globalParams": globalParams,
                    "locations": locations,
                    "timeout": timeout,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteDeleteProcessInstanceById(FastMCPTool):
    name = "write_delete_process_instance_by_id"
    description = "deleteProcessInstanceById"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "string", "description": "路径参数 projectCode"},
            "id": {"type": "string", "description": "路径参数 id"},
        },
        "required": ["projectCode", "id"],
    }

    async def _run(self, projectCode, id) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "DELETE",
                f"/projects/{projectCode}/process-instances/{id}",
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteBatchDeleteProcessInstanceByIds(FastMCPTool):
    name = "write_batch_delete_process_instance_by_ids"
    description = "batchDeleteProcessInstanceByIds"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "string", "description": "路径参数 projectCode"},
            "processInstanceIds": {"type": "string", "description": "流程实例ID集合，如果有多个流程实例则用 \",\" 分隔"},
        },
        "required": ["projectCode", "processInstanceIds"],
    }

    async def _run(self, projectCode, processInstanceIds) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/projects/{projectCode}/process-instances/batch-delete",
                params={
                    "processInstanceIds": processInstanceIds,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteStartStreamTaskInstance(FastMCPTool):
    name = "write_start_stream_task_instance"
    description = "startTaskInstance"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "string", "description": "路径参数 projectCode"},
            "code": {"type": "string", "description": "路径参数 code"},
            "version": {"type": "integer", "description": "版本号"},
            "warningGroupId": {"type": "integer", "description": "发送组ID"},
            "workerGroup": {"type": "string", "description": "worker群组"},
            "tenantCode": {"type": "string", "description": "操作系统租户"},
            "environmentCode": {"type": "integer", "description": "环境代码"},
            "startParams": {"type": "string", "description": ""},
            "dryRun": {"type": "integer", "description": "是否空跑"},
        },
        "required": ["projectCode", "code", "version"],
    }

    async def _run(self, projectCode, code, version, warningGroupId, workerGroup, tenantCode, environmentCode, startParams, dryRun) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/projects/{projectCode}/executors/task-instance/{code}/start",
                params={
                    "version": version,
                    "warningGroupId": warningGroupId,
                    "workerGroup": workerGroup,
                    "tenantCode": tenantCode,
                    "environmentCode": environmentCode,
                    "startParams": startParams,
                    "dryRun": dryRun,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteStartProcessInstance(FastMCPTool):
    name = "write_start_process_instance"
    description = "startProcessInstance"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "string", "description": "路径参数 projectCode"},
            "processDefinitionCode": {"type": "integer", "description": "流程定义编码"},
            "scheduleTime": {"type": "string", "description": "定时时间,空字符串表示当前天"},
            "failureStrategy": {"type": "string", "description": "失败策略"},
            "startNodeList": {"type": "string", "description": "开始节点列表(节点name)"},
            "taskDependType": {"type": "string", "description": "任务依赖类型"},
            "execType": {"type": "string", "description": "指令类型"},
            "warningType": {"type": "string", "description": "发送策略"},
            "warningGroupId": {"type": "integer", "description": "发送组ID"},
            "runMode": {"type": "string", "description": "运行模式"},
            "processInstancePriority": {"type": "string", "description": "流程实例优先级"},
            "workerGroup": {"type": "string", "description": "worker群组"},
            "tenantCode": {"type": "string", "description": "操作系统租户"},
            "environmentCode": {"type": "integer", "description": "环境代码"},
            "timeout": {"type": "integer", "description": "超时时间"},
            "startParams": {"type": "string", "description": ""},
            "expectedParallelismNumber": {"type": "integer", "description": "补数任务自定义并行度"},
            "dryRun": {"type": "integer", "description": "是否空跑"},
            "testFlag": {"type": "integer", "description": "测试标识"},
            "complementDependentMode": {"type": "string", "description": "补数依赖的类型"},
            "version": {"type": "integer", "description": ""},
            "allLevelDependent": {"type": "boolean", "description": "ALL_LEVEL_DEPENDENT"},
            "executionOrder": {"type": "string", "description": "EXECUTION_ORDER"},
        },
        "required": ["projectCode", "processDefinitionCode", "scheduleTime", "failureStrategy", "warningType", "processInstancePriority"],
    }

    async def _run(self, projectCode, processDefinitionCode, scheduleTime, failureStrategy, startNodeList, taskDependType, execType, warningType, warningGroupId, runMode, processInstancePriority, workerGroup, tenantCode, environmentCode, timeout, startParams, expectedParallelismNumber, dryRun, testFlag, complementDependentMode, version, allLevelDependent, executionOrder) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/projects/{projectCode}/executors/start-process-instance",
                params={
                    "processDefinitionCode": processDefinitionCode,
                    "scheduleTime": scheduleTime,
                    "failureStrategy": failureStrategy,
                    "startNodeList": startNodeList,
                    "taskDependType": taskDependType,
                    "execType": execType,
                    "warningType": warningType,
                    "warningGroupId": warningGroupId,
                    "runMode": runMode,
                    "processInstancePriority": processInstancePriority,
                    "workerGroup": workerGroup,
                    "tenantCode": tenantCode,
                    "environmentCode": environmentCode,
                    "timeout": timeout,
                    "startParams": startParams,
                    "expectedParallelismNumber": expectedParallelismNumber,
                    "dryRun": dryRun,
                    "testFlag": testFlag,
                    "complementDependentMode": complementDependentMode,
                    "version": version,
                    "allLevelDependent": allLevelDependent,
                    "executionOrder": executionOrder,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteStartCheckProcessDefinition(FastMCPTool):
    name = "write_start_check_process_definition"
    description = "startCheckProcessDefinition"
    schema = {
        "type": "object",
        "properties": {
            "processDefinitionCode": {"type": "integer", "description": "流程定义编码"},
        },
        "required": ["processDefinitionCode"],
    }

    async def _run(self, processDefinitionCode) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/projects/{projectCode}/executors/start-check",
                params={
                    "processDefinitionCode": processDefinitionCode,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteExecute(FastMCPTool):
    name = "write_execute"
    description = "execute"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "string", "description": "路径参数 projectCode"},
            "processInstanceId": {"type": "integer", "description": "流程实例ID"},
            "executeType": {"type": "string", "description": "执行类型"},
        },
        "required": ["projectCode", "processInstanceId", "executeType"],
    }

    async def _run(self, projectCode, processInstanceId, executeType) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/projects/{projectCode}/executors/execute",
                params={
                    "processInstanceId": processInstanceId,
                    "executeType": executeType,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteExecuteTask(FastMCPTool):
    name = "write_execute_task"
    description = "execute-task"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "string", "description": "路径参数 projectCode"},
            "processInstanceId": {"type": "integer", "description": "流程实例ID"},
            "startNodeList": {"type": "string", "description": "开始节点列表(节点name)"},
            "taskDependType": {"type": "string", "description": "任务依赖类型"},
        },
        "required": ["projectCode", "processInstanceId", "startNodeList", "taskDependType"],
    }

    async def _run(self, projectCode, processInstanceId, startNodeList, taskDependType) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/projects/{projectCode}/executors/execute-task",
                params={
                    "processInstanceId": processInstanceId,
                    "startNodeList": startNodeList,
                    "taskDependType": taskDependType,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteBatchStartProcessInstance(FastMCPTool):
    name = "write_batch_start_process_instance"
    description = "batchStartProcessInstance"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "string", "description": "路径参数 projectCode"},
            "processDefinitionCodes": {"type": "string", "description": "流程定义编码列表"},
            "scheduleTime": {"type": "string", "description": "定时时间,空字符串表示当前天"},
            "failureStrategy": {"type": "string", "description": "失败策略"},
            "startNodeList": {"type": "string", "description": "开始节点列表(节点name)"},
            "taskDependType": {"type": "string", "description": "任务依赖类型"},
            "execType": {"type": "string", "description": "指令类型"},
            "warningType": {"type": "string", "description": "发送策略"},
            "warningGroupId": {"type": "integer", "description": "发送组ID"},
            "runMode": {"type": "string", "description": "运行模式"},
            "processInstancePriority": {"type": "string", "description": "流程实例优先级"},
            "workerGroup": {"type": "string", "description": "worker群组"},
            "tenantCode": {"type": "string", "description": "操作系统租户"},
            "environmentCode": {"type": "integer", "description": "环境代码"},
            "timeout": {"type": "integer", "description": "超时时间"},
            "startParams": {"type": "string", "description": ""},
            "expectedParallelismNumber": {"type": "integer", "description": "补数任务自定义并行度"},
            "dryRun": {"type": "integer", "description": "是否空跑"},
            "testFlag": {"type": "integer", "description": "测试标识"},
            "complementDependentMode": {"type": "string", "description": "补数依赖的类型"},
            "allLevelDependent": {"type": "boolean", "description": "ALL_LEVEL_DEPENDENT"},
            "executionOrder": {"type": "string", "description": "EXECUTION_ORDER"},
        },
        "required": ["projectCode", "processDefinitionCodes", "scheduleTime", "failureStrategy", "warningType", "warningGroupId", "processInstancePriority"],
    }

    async def _run(self, projectCode, processDefinitionCodes, scheduleTime, failureStrategy, startNodeList, taskDependType, execType, warningType, warningGroupId, runMode, processInstancePriority, workerGroup, tenantCode, environmentCode, timeout, startParams, expectedParallelismNumber, dryRun, testFlag, complementDependentMode, allLevelDependent, executionOrder) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/projects/{projectCode}/executors/batch-start-process-instance",
                params={
                    "processDefinitionCodes": processDefinitionCodes,
                    "scheduleTime": scheduleTime,
                    "failureStrategy": failureStrategy,
                    "startNodeList": startNodeList,
                    "taskDependType": taskDependType,
                    "execType": execType,
                    "warningType": warningType,
                    "warningGroupId": warningGroupId,
                    "runMode": runMode,
                    "processInstancePriority": processInstancePriority,
                    "workerGroup": workerGroup,
                    "tenantCode": tenantCode,
                    "environmentCode": environmentCode,
                    "timeout": timeout,
                    "startParams": startParams,
                    "expectedParallelismNumber": expectedParallelismNumber,
                    "dryRun": dryRun,
                    "testFlag": testFlag,
                    "complementDependentMode": complementDependentMode,
                    "allLevelDependent": allLevelDependent,
                    "executionOrder": executionOrder,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteBatchExecute(FastMCPTool):
    name = "write_batch_execute"
    description = "batchExecute"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "string", "description": "路径参数 projectCode"},
            "processInstanceIds": {"type": "string", "description": "流程实例ID集合，如果有多个流程实例则用 \",\" 分隔"},
            "executeType": {"type": "string", "description": "执行类型"},
        },
        "required": ["projectCode", "processInstanceIds", "executeType"],
    }

    async def _run(self, projectCode, processInstanceIds, executeType) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/projects/{projectCode}/executors/batch-execute",
                params={
                    "processInstanceIds": processInstanceIds,
                    "executeType": executeType,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteVerifyEnvironment(FastMCPTool):
    name = "write_verify_environment"
    description = "verifyEnvironment"
    schema = {
        "type": "object",
        "properties": {
            "environmentName": {"type": "string", "description": "环境名称"},
        },
        "required": ["environmentName"],
    }

    async def _run(self, environmentName) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/environment/verify-environment",
                params={
                    "environmentName": environmentName,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteUpdateEnvironment(FastMCPTool):
    name = "write_update_environment"
    description = "updateEnvironment"
    schema = {
        "type": "object",
        "properties": {
            "code": {"type": "integer", "description": "环境代码"},
            "name": {"type": "string", "description": "环境名称"},
            "config": {"type": "string", "description": "环境配置"},
            "description": {"type": "string", "description": "环境描述"},
            "workerGroups": {"type": "string", "description": "Worker工作组列表"},
        },
        "required": ["code", "name", "config"],
    }

    async def _run(self, code, name, config, description, workerGroups) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/environment/update",
                params={
                    "code": code,
                    "name": name,
                    "config": config,
                    "description": description,
                    "workerGroups": workerGroups,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteDeleteEnvironment(FastMCPTool):
    name = "write_delete_environment"
    description = "deleteEnvironmentByCode"
    schema = {
        "type": "object",
        "properties": {
            "environmentCode": {"type": "integer", "description": "环境代码"},
        },
        "required": ["environmentCode"],
    }

    async def _run(self, environmentCode) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/environment/delete",
                params={
                    "environmentCode": environmentCode,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteCreateEnvironment(FastMCPTool):
    name = "write_create_environment"
    description = "createEnvironment"
    schema = {
        "type": "object",
        "properties": {
            "name": {"type": "string", "description": "环境名称"},
            "config": {"type": "string", "description": "环境配置"},
            "description": {"type": "string", "description": "环境描述"},
            "workerGroups": {"type": "string", "description": "Worker工作组列表"},
        },
        "required": ["name", "config"],
    }

    async def _run(self, name, config, description, workerGroups) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/environment/create",
                params={
                    "name": name,
                    "config": config,
                    "description": description,
                    "workerGroups": workerGroups,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteSignOut(FastMCPTool):
    name = "write_sign_out"
    description = "signOut"
    schema = {
        "type": "object",
        "properties": {
        },
        "required": [],
    }

    async def _run(self, ) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/signOut",
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteLogin(FastMCPTool):
    name = "write_login"
    description = "login"
    schema = {
        "type": "object",
        "properties": {
            "userName": {"type": "string", "description": "用户名"},
            "userPassword": {"type": "string", "description": "用户密码"},
        },
        "required": ["userName", "userPassword"],
    }

    async def _run(self, userName, userPassword) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/login",
                params={
                    "userName": userName,
                    "userPassword": userPassword,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteClearCookieSessionId(FastMCPTool):
    name = "write_clear_cookie_session_id"
    description = "clearCookieSessionId"
    schema = {
        "type": "object",
        "properties": {
        },
        "required": [],
    }

    async def _run(self, ) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "DELETE",
                f"/cookies",
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteUpdateUser(FastMCPTool):
    name = "write_update_user"
    description = "updateUser"
    schema = {
        "type": "object",
        "properties": {
            "id": {"type": "integer", "description": "用户ID"},
            "userName": {"type": "string", "description": "用户名"},
            "userPassword": {"type": "string", "description": "用户密码"},
            "queue": {"type": "string", "description": "使用的队列"},
            "email": {"type": "string", "description": "邮箱"},
            "tenantId": {"type": "integer", "description": "租户ID"},
            "phone": {"type": "string", "description": "手机号"},
            "state": {"type": "integer", "description": "状态"},
            "timeZone": {"type": "string", "description": ""},
        },
        "required": ["id", "userName", "userPassword", "email", "tenantId"],
    }

    async def _run(self, id, userName, userPassword, queue, email, tenantId, phone, state, timeZone) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/users/update",
                params={
                    "id": id,
                    "userName": userName,
                    "userPassword": userPassword,
                    "queue": queue,
                    "email": email,
                    "tenantId": tenantId,
                    "phone": phone,
                    "state": state,
                    "timeZone": timeZone,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteRevokeProject(FastMCPTool):
    name = "write_revoke_project"
    description = "revokeProject"
    schema = {
        "type": "object",
        "properties": {
            "userId": {"type": "integer", "description": "用户ID"},
            "projectCode": {"type": "integer", "description": "项目Code"},
        },
        "required": ["userId", "projectCode"],
    }

    async def _run(self, userId, projectCode) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/users/revoke-project",
                params={
                    "userId": userId,
                    "projectCode": projectCode,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteRevokeProjectById(FastMCPTool):
    name = "write_revoke_project_by_id"
    description = "revokeProjectById"
    schema = {
        "type": "object",
        "properties": {
            "userId": {"type": "integer", "description": "用户ID"},
            "projectIds": {"type": "string", "description": "项目IDS(字符串格式，多个项目以\",\"分割)"},
        },
        "required": ["userId", "projectIds"],
    }

    async def _run(self, userId, projectIds) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/users/revoke-project-by-id",
                params={
                    "userId": userId,
                    "projectIds": projectIds,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteRegisterUser(FastMCPTool):
    name = "write_register_user"
    description = "registerUser"
    schema = {
        "type": "object",
        "properties": {
            "userName": {"type": "string", "description": "用户名"},
            "userPassword": {"type": "string", "description": "用户密码"},
            "repeatPassword": {"type": "string", "description": "重复密码"},
            "email": {"type": "string", "description": "邮箱"},
        },
        "required": ["userName", "userPassword", "repeatPassword", "email"],
    }

    async def _run(self, userName, userPassword, repeatPassword, email) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/users/register",
                params={
                    "userName": userName,
                    "userPassword": userPassword,
                    "repeatPassword": repeatPassword,
                    "email": email,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteGrantUdfFunc(FastMCPTool):
    name = "write_grant_udf_func"
    description = "grantUDFFunc"
    schema = {
        "type": "object",
        "properties": {
            "userId": {"type": "integer", "description": "用户ID"},
            "udfIds": {"type": "string", "description": "udf函数id列表(字符串格式，多个udf函数ID以\",\"分割)"},
        },
        "required": ["userId", "udfIds"],
    }

    async def _run(self, userId, udfIds) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/users/grant-udf-func",
                params={
                    "userId": userId,
                    "udfIds": udfIds,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteGrantProject(FastMCPTool):
    name = "write_grant_project"
    description = "grantProject"
    schema = {
        "type": "object",
        "properties": {
            "userId": {"type": "integer", "description": "用户ID"},
            "projectIds": {"type": "string", "description": "项目IDS(字符串格式，多个项目以\",\"分割)"},
        },
        "required": ["userId", "projectIds"],
    }

    async def _run(self, userId, projectIds) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/users/grant-project",
                params={
                    "userId": userId,
                    "projectIds": projectIds,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteGrantProjectWithReadPerm(FastMCPTool):
    name = "write_grant_project_with_read_perm"
    description = "grantProjectWithReadPerm"
    schema = {
        "type": "object",
        "properties": {
            "userId": {"type": "integer", "description": "用户ID"},
            "projectIds": {"type": "string", "description": "项目IDS(字符串格式，多个项目以\",\"分割)"},
        },
        "required": ["userId", "projectIds"],
    }

    async def _run(self, userId, projectIds) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/users/grant-project-with-read-perm",
                params={
                    "userId": userId,
                    "projectIds": projectIds,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteGrantProjectByCode(FastMCPTool):
    name = "write_grant_project_by_code"
    description = "grantProjectByCode"
    schema = {
        "type": "object",
        "properties": {
            "userId": {"type": "integer", "description": "用户ID"},
            "projectCode": {"type": "integer", "description": "项目Code"},
        },
        "required": ["userId", "projectCode"],
    }

    async def _run(self, userId, projectCode) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/users/grant-project-by-code",
                params={
                    "userId": userId,
                    "projectCode": projectCode,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteGrantNamespace(FastMCPTool):
    name = "write_grant_namespace"
    description = "grantNamespace"
    schema = {
        "type": "object",
        "properties": {
            "userId": {"type": "integer", "description": "用户ID"},
            "namespaceIds": {"type": "string", "description": "NAMESPACE_IDS"},
        },
        "required": ["userId", "namespaceIds"],
    }

    async def _run(self, userId, namespaceIds) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/users/grant-namespace",
                params={
                    "userId": userId,
                    "namespaceIds": namespaceIds,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteGrantDataSource(FastMCPTool):
    name = "write_grant_data_source"
    description = "grantDataSource"
    schema = {
        "type": "object",
        "properties": {
            "userId": {"type": "integer", "description": "用户ID"},
            "datasourceIds": {"type": "string", "description": "数据源ID列表(字符串格式，多个数据源ID以\",\"分割)"},
        },
        "required": ["userId", "datasourceIds"],
    }

    async def _run(self, userId, datasourceIds) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/users/grant-datasource",
                params={
                    "userId": userId,
                    "datasourceIds": datasourceIds,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteDelUserById(FastMCPTool):
    name = "write_del_user_by_id"
    description = "delUserById"
    schema = {
        "type": "object",
        "properties": {
            "id": {"type": "integer", "description": "用户ID"},
        },
        "required": ["id"],
    }

    async def _run(self, id) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/users/delete",
                params={
                    "id": id,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteCreateUser(FastMCPTool):
    name = "write_create_user"
    description = "createUser"
    schema = {
        "type": "object",
        "properties": {
            "userName": {"type": "string", "description": "用户名"},
            "userPassword": {"type": "string", "description": "用户密码"},
            "tenantId": {"type": "integer", "description": "租户ID"},
            "queue": {"type": "string", "description": "使用的队列"},
            "email": {"type": "string", "description": "邮箱"},
            "phone": {"type": "string", "description": "手机号"},
            "state": {"type": "integer", "description": "状态"},
        },
        "required": ["userName", "userPassword", "tenantId", "email"],
    }

    async def _run(self, userName, userPassword, tenantId, queue, email, phone, state) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/users/create",
                params={
                    "userName": userName,
                    "userPassword": userPassword,
                    "tenantId": tenantId,
                    "queue": queue,
                    "email": email,
                    "phone": phone,
                    "state": state,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteBatchActivateUser(FastMCPTool):
    name = "write_batch_activate_user"
    description = "batchActivateUser"
    schema = {
        "type": "object",
        "properties": {
            "body": {"type": "string", "description": "请求体 JSON 字符串"},
        },
        "required": ["body"],
    }

    async def _run(self, body) -> Dict:
        client = DolphinSchedulerClient()
        try:
            body_data = json.loads(body) if body else None
            response = await client.request(
                "POST",
                f"/users/batch/activate",
                json_data=body_data,
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteActivateUser(FastMCPTool):
    name = "write_activate_user"
    description = "activateUser"
    schema = {
        "type": "object",
        "properties": {
            "userName": {"type": "string", "description": "用户名"},
        },
        "required": ["userName"],
    }

    async def _run(self, userName) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/users/activate",
                params={
                    "userName": userName,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteUpdateTenant(FastMCPTool):
    name = "write_update_tenant"
    description = "updateTenant"
    schema = {
        "type": "object",
        "properties": {
            "id": {"type": "string", "description": "路径参数 id"},
            "tenantCode": {"type": "string", "description": "操作系统租户"},
            "queueId": {"type": "integer", "description": "队列ID"},
            "description": {"type": "string", "description": "租户描述"},
        },
        "required": ["id", "tenantCode", "queueId"],
    }

    async def _run(self, id, tenantCode, queueId, description) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "PUT",
                f"/tenants/{id}",
                params={
                    "tenantCode": tenantCode,
                    "queueId": queueId,
                    "description": description,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteDeleteTenantById(FastMCPTool):
    name = "write_delete_tenant_by_id"
    description = "deleteTenantById"
    schema = {
        "type": "object",
        "properties": {
            "id": {"type": "string", "description": "路径参数 id"},
        },
        "required": ["id"],
    }

    async def _run(self, id) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "DELETE",
                f"/tenants/{id}",
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteCreateTenant(FastMCPTool):
    name = "write_create_tenant"
    description = "createTenant"
    schema = {
        "type": "object",
        "properties": {
            "tenantCode": {"type": "string", "description": "操作系统租户"},
            "queueId": {"type": "integer", "description": "队列ID"},
            "description": {"type": "string", "description": "租户描述"},
        },
        "required": ["tenantCode", "queueId"],
    }

    async def _run(self, tenantCode, queueId, description) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/tenants",
                params={
                    "tenantCode": tenantCode,
                    "queueId": queueId,
                    "description": description,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteUpdateToken(FastMCPTool):
    name = "write_update_token"
    description = "updateToken"
    schema = {
        "type": "object",
        "properties": {
            "id": {"type": "string", "description": "路径参数 id"},
            "userId": {"type": "integer", "description": "用户ID"},
            "expireTime": {"type": "string", "description": "安全令牌的过期时间"},
            "token": {"type": "string", "description": "安全令牌字符串，若未显式指定将会自动生成"},
        },
        "required": ["id", "userId", "expireTime"],
    }

    async def _run(self, id, userId, expireTime, token) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "PUT",
                f"/access-tokens/{id}",
                params={
                    "userId": userId,
                    "expireTime": expireTime,
                    "token": token,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteDelAccessTokenById(FastMCPTool):
    name = "write_del_access_token_by_id"
    description = "deleteToken"
    schema = {
        "type": "object",
        "properties": {
            "id": {"type": "string", "description": "路径参数 id"},
        },
        "required": ["id"],
    }

    async def _run(self, id) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "DELETE",
                f"/access-tokens/{id}",
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteCreateToken(FastMCPTool):
    name = "write_create_token"
    description = "createToken"
    schema = {
        "type": "object",
        "properties": {
            "userId": {"type": "integer", "description": "用户ID"},
            "expireTime": {"type": "string", "description": "安全令牌的过期时间"},
            "token": {"type": "string", "description": "安全令牌字符串，若未显式指定将会自动生成"},
        },
        "required": ["userId", "expireTime"],
    }

    async def _run(self, userId, expireTime, token) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/access-tokens",
                params={
                    "userId": userId,
                    "expireTime": expireTime,
                    "token": token,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteGenerateToken(FastMCPTool):
    name = "write_generate_token"
    description = "generateToken"
    schema = {
        "type": "object",
        "properties": {
            "userId": {"type": "integer", "description": ""},
            "expireTime": {"type": "string", "description": ""},
        },
        "required": ["userId", "expireTime"],
    }

    async def _run(self, userId, expireTime) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/access-tokens/generate",
                params={
                    "userId": userId,
                    "expireTime": expireTime,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteCreateResource(FastMCPTool):
    name = "write_create_resource"
    description = "createResource"
    schema = {
        "type": "object",
        "properties": {
            "type": {"type": "string", "description": "资源文件类型"},
            "name": {"type": "string", "description": "资源文件名称"},
            "currentDir": {"type": "string", "description": "RESOURCE_CURRENT_DIR"},
            "body": {"type": "string", "description": "请求体 JSON 字符串"},
        },
        "required": ["type", "name", "currentDir", "body"],
    }

    async def _run(self, type, name, currentDir, body) -> Dict:
        client = DolphinSchedulerClient()
        try:
            body_data = json.loads(body) if body else None
            response = await client.request(
                "POST",
                f"/resources",
                params={
                    "type": type,
                    "name": name,
                    "currentDir": currentDir,
                },
                json_data=body_data,
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteUpdateResource(FastMCPTool):
    name = "write_update_resource"
    description = "updateResource"
    schema = {
        "type": "object",
        "properties": {
            "fullName": {"type": "string", "description": "RESOURCE_FULLNAME"},
            "tenantCode": {"type": "string", "description": "操作系统租户"},
            "type": {"type": "string", "description": "资源文件类型"},
            "name": {"type": "string", "description": "资源文件名称"},
            "body": {"type": "string", "description": "请求体 JSON 字符串"},
        },
        "required": ["fullName", "tenantCode", "type", "name", "body"],
    }

    async def _run(self, fullName, tenantCode, type, name, body) -> Dict:
        client = DolphinSchedulerClient()
        try:
            body_data = json.loads(body) if body else None
            response = await client.request(
                "PUT",
                f"/resources",
                params={
                    "fullName": fullName,
                    "tenantCode": tenantCode,
                    "type": type,
                    "name": name,
                },
                json_data=body_data,
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteDeleteResource(FastMCPTool):
    name = "write_delete_resource"
    description = "deleteResource"
    schema = {
        "type": "object",
        "properties": {
            "fullName": {"type": "string", "description": "RESOURCE_FULLNAME"},
            "tenantCode": {"type": "string", "description": ""},
        },
        "required": ["fullName"],
    }

    async def _run(self, fullName, tenantCode) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "DELETE",
                f"/resources",
                params={
                    "fullName": fullName,
                    "tenantCode": tenantCode,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteUpdateResourceContent(FastMCPTool):
    name = "write_update_resource_content"
    description = "updateResourceContent"
    schema = {
        "type": "object",
        "properties": {
            "fullName": {"type": "string", "description": "FULL_NAME"},
            "tenantCode": {"type": "string", "description": "操作系统租户"},
            "content": {"type": "string", "description": "资源文件内容"},
        },
        "required": ["fullName", "tenantCode", "content"],
    }

    async def _run(self, fullName, tenantCode, content) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "PUT",
                f"/resources/update-content",
                params={
                    "fullName": fullName,
                    "tenantCode": tenantCode,
                    "content": content,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteUpdateUdfFunc(FastMCPTool):
    name = "write_update_udf_func"
    description = "updateUdfFunc"
    schema = {
        "type": "object",
        "properties": {
            "id": {"type": "string", "description": "路径参数 id"},
            "type": {"type": "string", "description": "UDF类型"},
            "funcName": {"type": "string", "description": "函数名称"},
            "className": {"type": "string", "description": "包名类名"},
            "argTypes": {"type": "string", "description": "参数"},
            "database": {"type": "string", "description": "数据库名"},
            "description": {"type": "string", "description": "udf描述，使用说明"},
            "fullName": {"type": "string", "description": ""},
        },
        "required": ["id", "type", "funcName", "className", "fullName"],
    }

    async def _run(self, id, type, funcName, className, argTypes, database, description, fullName) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "PUT",
                f"/resources/udf-func/{id}",
                params={
                    "type": type,
                    "funcName": funcName,
                    "className": className,
                    "argTypes": argTypes,
                    "database": database,
                    "description": description,
                    "fullName": fullName,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteDeleteUdfFunc(FastMCPTool):
    name = "write_delete_udf_func"
    description = "deleteUdfFunc"
    schema = {
        "type": "object",
        "properties": {
            "id": {"type": "string", "description": "路径参数 id"},
        },
        "required": ["id"],
    }

    async def _run(self, id) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "DELETE",
                f"/resources/udf-func/{id}",
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteCreateUdfFunc(FastMCPTool):
    name = "write_create_udf_func"
    description = "createUdfFunc"
    schema = {
        "type": "object",
        "properties": {
            "type": {"type": "string", "description": "UDF类型"},
            "funcName": {"type": "string", "description": "函数名称"},
            "className": {"type": "string", "description": "包名类名"},
            "fullName": {"type": "string", "description": ""},
            "argTypes": {"type": "string", "description": "参数"},
            "database": {"type": "string", "description": "数据库名"},
            "description": {"type": "string", "description": "udf描述，使用说明"},
        },
        "required": ["type", "funcName", "className", "fullName"],
    }

    async def _run(self, type, funcName, className, fullName, argTypes, database, description) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/resources/udf-func",
                params={
                    "type": type,
                    "funcName": funcName,
                    "className": className,
                    "fullName": fullName,
                    "argTypes": argTypes,
                    "database": database,
                    "description": description,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteCreateResourceFile(FastMCPTool):
    name = "write_create_resource_file"
    description = "onlineCreateResource"
    schema = {
        "type": "object",
        "properties": {
            "type": {"type": "string", "description": "资源文件类型"},
            "fileName": {"type": "string", "description": "资源文件名称"},
            "suffix": {"type": "string", "description": "资源文件后缀"},
            "content": {"type": "string", "description": "资源文件内容"},
            "currentDir": {"type": "string", "description": "当前资源目录"},
        },
        "required": ["type", "fileName", "suffix", "content", "currentDir"],
    }

    async def _run(self, type, fileName, suffix, content, currentDir) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/resources/online-create",
                params={
                    "type": type,
                    "fileName": fileName,
                    "suffix": suffix,
                    "content": content,
                    "currentDir": currentDir,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteCreateDirectory(FastMCPTool):
    name = "write_create_directory"
    description = "createDirectory"
    schema = {
        "type": "object",
        "properties": {
            "type": {"type": "string", "description": "资源文件类型"},
            "name": {"type": "string", "description": "资源文件名称"},
            "pid": {"type": "integer", "description": "资源父目录ID"},
            "currentDir": {"type": "string", "description": "RESOURCE_CURRENT_DIR"},
        },
        "required": ["type", "name", "pid", "currentDir"],
    }

    async def _run(self, type, name, pid, currentDir) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/resources/directory",
                params={
                    "type": type,
                    "name": name,
                    "pid": pid,
                    "currentDir": currentDir,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteDeleteDataTransferData(FastMCPTool):
    name = "write_delete_data_transfer_data"
    description = "deleteDataTransferData"
    schema = {
        "type": "object",
        "properties": {
            "days": {"type": "integer", "description": "N days ago"},
        },
        "required": ["days"],
    }

    async def _run(self, days) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "DELETE",
                f"/resources/data-transfer",
                params={
                    "days": days,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteUpdateQueue(FastMCPTool):
    name = "write_update_queue"
    description = "updateQueue"
    schema = {
        "type": "object",
        "properties": {
            "id": {"type": "string", "description": "路径参数 id"},
            "queue": {"type": "string", "description": "hadoop yarn队列名"},
            "queueName": {"type": "string", "description": "队列名"},
        },
        "required": ["id", "queue", "queueName"],
    }

    async def _run(self, id, queue, queueName) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "PUT",
                f"/queues/{id}",
                params={
                    "queue": queue,
                    "queueName": queueName,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteDeleteQueueById(FastMCPTool):
    name = "write_delete_queue_by_id"
    description = "deleteQueueById"
    schema = {
        "type": "object",
        "properties": {
            "id": {"type": "string", "description": "路径参数 id"},
        },
        "required": ["id"],
    }

    async def _run(self, id) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "DELETE",
                f"/queues/{id}",
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteCreateQueue(FastMCPTool):
    name = "write_create_queue"
    description = "createQueue"
    schema = {
        "type": "object",
        "properties": {
            "queue": {"type": "string", "description": "hadoop yarn队列名"},
            "queueName": {"type": "string", "description": "队列名"},
        },
        "required": ["queue", "queueName"],
    }

    async def _run(self, queue, queueName) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/queues",
                params={
                    "queue": queue,
                    "queueName": queueName,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteVerifyQueue(FastMCPTool):
    name = "write_verify_queue"
    description = "verifyQueue"
    schema = {
        "type": "object",
        "properties": {
            "queue": {"type": "string", "description": "hadoop yarn队列名"},
            "queueName": {"type": "string", "description": "队列名"},
        },
        "required": ["queue", "queueName"],
    }

    async def _run(self, queue, queueName) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/queues/verify",
                params={
                    "queue": queue,
                    "queueName": queueName,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteVerifyCluster(FastMCPTool):
    name = "write_verify_cluster"
    description = "verifyCluster"
    schema = {
        "type": "object",
        "properties": {
            "clusterName": {"type": "string", "description": "集群名称"},
        },
        "required": ["clusterName"],
    }

    async def _run(self, clusterName) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/cluster/verify-cluster",
                params={
                    "clusterName": clusterName,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteUpdateCluster(FastMCPTool):
    name = "write_update_cluster"
    description = "updateCluster"
    schema = {
        "type": "object",
        "properties": {
            "code": {"type": "integer", "description": "集群代码"},
            "name": {"type": "string", "description": "集群名称"},
            "config": {"type": "string", "description": "集群配置"},
            "description": {"type": "string", "description": "集群描述"},
        },
        "required": ["code", "name", "config"],
    }

    async def _run(self, code, name, config, description) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/cluster/update",
                params={
                    "code": code,
                    "name": name,
                    "config": config,
                    "description": description,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteDeleteCluster(FastMCPTool):
    name = "write_delete_cluster"
    description = "deleteClusterByCode"
    schema = {
        "type": "object",
        "properties": {
            "clusterCode": {"type": "integer", "description": "集群代码"},
        },
        "required": ["clusterCode"],
    }

    async def _run(self, clusterCode) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/cluster/delete",
                params={
                    "clusterCode": clusterCode,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteCreateCluster(FastMCPTool):
    name = "write_create_cluster"
    description = "createCluster"
    schema = {
        "type": "object",
        "properties": {
            "name": {"type": "string", "description": "集群名称"},
            "config": {"type": "string", "description": "集群配置"},
            "description": {"type": "string", "description": "集群描述"},
        },
        "required": ["name", "config"],
    }

    async def _run(self, name, config, description) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/cluster/create",
                params={
                    "name": name,
                    "config": config,
                    "description": description,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteUpdateProjectParameter(FastMCPTool):
    name = "write_update_project_parameter"
    description = "updateProjectParameter"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "string", "description": "路径参数 projectCode"},
            "code": {"type": "string", "description": "路径参数 code"},
            "projectParameterName": {"type": "string", "description": "项目参数名称"},
            "projectParameterValue": {"type": "string", "description": "项目参数值"},
        },
        "required": ["projectCode", "code", "projectParameterName", "projectParameterValue"],
    }

    async def _run(self, projectCode, code, projectParameterName, projectParameterValue) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "PUT",
                f"/projects/{projectCode}/project-parameter/{code}",
                params={
                    "projectParameterName": projectParameterName,
                    "projectParameterValue": projectParameterValue,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteCreateProjectParameter(FastMCPTool):
    name = "write_create_project_parameter"
    description = "createProjectParameter"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "string", "description": "路径参数 projectCode"},
            "projectParameterName": {"type": "string", "description": "项目参数名称"},
            "projectParameterValue": {"type": "string", "description": "项目参数值"},
        },
        "required": ["projectCode", "projectParameterName", "projectParameterValue"],
    }

    async def _run(self, projectCode, projectParameterName, projectParameterValue) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/projects/{projectCode}/project-parameter",
                params={
                    "projectParameterName": projectParameterName,
                    "projectParameterValue": projectParameterValue,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteDeleteProjectParametersByCode(FastMCPTool):
    name = "write_delete_project_parameters_by_code"
    description = "deleteProjectParametersByCode"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "string", "description": "路径参数 projectCode"},
            "code": {"type": "string", "description": "项目参数code"},
        },
        "required": ["projectCode", "code"],
    }

    async def _run(self, projectCode, code) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/projects/{projectCode}/project-parameter/delete",
                params={
                    "code": code,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteBatchDeleteProjectParametersByCodes(FastMCPTool):
    name = "write_batch_delete_project_parameters_by_codes"
    description = "batchDeleteProjectParametersByCodes"
    schema = {
        "type": "object",
        "properties": {
            "projectCode": {"type": "string", "description": "路径参数 projectCode"},
            "codes": {"type": "string", "description": "项目参数code"},
        },
        "required": ["projectCode", "codes"],
    }

    async def _run(self, projectCode, codes) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/projects/{projectCode}/project-parameter/batch-delete",
                params={
                    "codes": codes,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteUpdateProject(FastMCPTool):
    name = "write_update_project"
    description = "update"
    schema = {
        "type": "object",
        "properties": {
            "code": {"type": "string", "description": "路径参数 code"},
            "projectName": {"type": "string", "description": "项目名称"},
            "description": {"type": "string", "description": "项目描述"},
        },
        "required": ["code", "projectName"],
    }

    async def _run(self, code, projectName, description) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "PUT",
                f"/projects/{code}",
                params={
                    "projectName": projectName,
                    "description": description,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteDeleteProject(FastMCPTool):
    name = "write_delete_project"
    description = "delete"
    schema = {
        "type": "object",
        "properties": {
            "code": {"type": "string", "description": "路径参数 code"},
        },
        "required": ["code"],
    }

    async def _run(self, code) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "DELETE",
                f"/projects/{code}",
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


class WriteCreateProject(FastMCPTool):
    name = "write_create_project"
    description = "create"
    schema = {
        "type": "object",
        "properties": {
            "projectName": {"type": "string", "description": "项目名称"},
            "description": {"type": "string", "description": "项目描述"},
        },
        "required": ["projectName"],
    }

    async def _run(self, projectName, description) -> Dict:
        client = DolphinSchedulerClient()
        try:
            response = await client.request(
                "POST",
                f"/projects",
                params={
                    "projectName": projectName,
                    "description": description,
                },
            )
            return {"success": True, "data": response}
        finally:
            await client.close()


def register_write_tools(mcp: FastMCP) -> None:
    """Register all write operation tools."""
    WriteCreateNamespace.register(mcp)
    WriteVerifyNamespace.register(mcp)
    WriteDelNamespaceById.register(mcp)
    WriteAssignWorkerGroups.register(mcp)
    WriteSaveWorkerGroup.register(mcp)
    WriteDeleteWorkerGroupById.register(mcp)
    WriteEnableProjectPreference.register(mcp)
    WriteUpdateProjectPreference.register(mcp)
    WriteUpdateTaskDefinition.register(mcp)
    WriteDeleteTaskDefinitionByCode.register(mcp)
    WriteUpdateTaskWithUpstream.register(mcp)
    WriteCreateTaskDefinition.register(mcp)
    WriteReleaseTaskDefinition.register(mcp)
    WriteCreateTaskBindsWorkFlow.register(mcp)
    WriteDeleteTaskDefinitionVersion.register(mcp)
    WriteStopTask.register(mcp)
    WriteTaskSavePoint.register(mcp)
    WriteForceTaskSuccess.register(mcp)
    WriteRemoveTaskInstanceCache.register(mcp)
    WriteUpdateTaskGroup.register(mcp)
    WriteStartTaskGroup.register(mcp)
    WriteModifyPriority.register(mcp)
    WriteForceStart.register(mcp)
    WriteCreateTaskGroup.register(mcp)
    WriteCloseTaskGroup.register(mcp)
    WriteAddFavTask.register(mcp)
    WriteDeleteFavTask.register(mcp)
    WriteUpdateAlertPluginInstanceById.register(mcp)
    WriteDeleteAlertPluginInstance.register(mcp)
    WriteCreateAlertPluginInstance.register(mcp)
    WriteTestSendAlertPluginInstance.register(mcp)
    WriteUpdateAlertGroupById.register(mcp)
    WriteDeleteAlertGroupById.register(mcp)
    WriteCreateAlertGroup.register(mcp)
    WriteQueryAlertGroupById.register(mcp)
    WriteUpdateSchedule.register(mcp)
    WriteDeleteScheduleById.register(mcp)
    WriteUpdateScheduleByProcessDefinitionCode.register(mcp)
    WriteCreateSchedule.register(mcp)
    WritePublishScheduleOnline.register(mcp)
    WriteOfflineSchedule.register(mcp)
    WritePreviewSchedule.register(mcp)
    WriteQueryScheduleList.register(mcp)
    WriteCreateProcessTaskRelation.register(mcp)
    WriteDeleteUpstreamRelation.register(mcp)
    WriteDeleteDownstreamRelation.register(mcp)
    WriteDeleteTaskProcessRelation.register(mcp)
    WriteDeleteEdge.register(mcp)
    WriteVerifyTaskCanDelete.register(mcp)
    WriteUpdateDataSource.register(mcp)
    WriteDeleteDataSource.register(mcp)
    WriteCreateDataSource.register(mcp)
    WriteConnectDataSource.register(mcp)
    WriteUpdateProcessDefinition.register(mcp)
    WriteDeleteProcessDefinitionByCode.register(mcp)
    WriteCreateProcessDefinition.register(mcp)
    WriteReleaseProcessDefinition.register(mcp)
    WriteImportProcessDefinition.register(mcp)
    WriteMoveProcessDefinition.register(mcp)
    WriteBatchExportProcessDefinitionByCodes.register(mcp)
    WriteBatchDeleteProcessDefinitionByCodes.register(mcp)
    WriteCopyProcessDefinition.register(mcp)
    WriteDeleteProcessDefinitionVersion.register(mcp)
    WriteUpdateProcessInstance.register(mcp)
    WriteDeleteProcessInstanceById.register(mcp)
    WriteBatchDeleteProcessInstanceByIds.register(mcp)
    WriteStartStreamTaskInstance.register(mcp)
    WriteStartProcessInstance.register(mcp)
    WriteStartCheckProcessDefinition.register(mcp)
    WriteExecute.register(mcp)
    WriteExecuteTask.register(mcp)
    WriteBatchStartProcessInstance.register(mcp)
    WriteBatchExecute.register(mcp)
    WriteVerifyEnvironment.register(mcp)
    WriteUpdateEnvironment.register(mcp)
    WriteDeleteEnvironment.register(mcp)
    WriteCreateEnvironment.register(mcp)
    WriteSignOut.register(mcp)
    WriteLogin.register(mcp)
    WriteClearCookieSessionId.register(mcp)
    WriteUpdateUser.register(mcp)
    WriteRevokeProject.register(mcp)
    WriteRevokeProjectById.register(mcp)
    WriteRegisterUser.register(mcp)
    WriteGrantUdfFunc.register(mcp)
    WriteGrantProject.register(mcp)
    WriteGrantProjectWithReadPerm.register(mcp)
    WriteGrantProjectByCode.register(mcp)
    WriteGrantNamespace.register(mcp)
    WriteGrantDataSource.register(mcp)
    WriteDelUserById.register(mcp)
    WriteCreateUser.register(mcp)
    WriteBatchActivateUser.register(mcp)
    WriteActivateUser.register(mcp)
    WriteUpdateTenant.register(mcp)
    WriteDeleteTenantById.register(mcp)
    WriteCreateTenant.register(mcp)
    WriteUpdateToken.register(mcp)
    WriteDelAccessTokenById.register(mcp)
    WriteCreateToken.register(mcp)
    WriteGenerateToken.register(mcp)
    WriteCreateResource.register(mcp)
    WriteUpdateResource.register(mcp)
    WriteDeleteResource.register(mcp)
    WriteUpdateResourceContent.register(mcp)
    WriteUpdateUdfFunc.register(mcp)
    WriteDeleteUdfFunc.register(mcp)
    WriteCreateUdfFunc.register(mcp)
    WriteCreateResourceFile.register(mcp)
    WriteCreateDirectory.register(mcp)
    WriteDeleteDataTransferData.register(mcp)
    WriteUpdateQueue.register(mcp)
    WriteDeleteQueueById.register(mcp)
    WriteCreateQueue.register(mcp)
    WriteVerifyQueue.register(mcp)
    WriteVerifyCluster.register(mcp)
    WriteUpdateCluster.register(mcp)
    WriteDeleteCluster.register(mcp)
    WriteCreateCluster.register(mcp)
    WriteUpdateProjectParameter.register(mcp)
    WriteCreateProjectParameter.register(mcp)
    WriteDeleteProjectParametersByCode.register(mcp)
    WriteBatchDeleteProjectParametersByCodes.register(mcp)
    WriteUpdateProject.register(mcp)
    WriteDeleteProject.register(mcp)
    WriteCreateProject.register(mcp)
