# __init__.py
"""Tools package for DolphinScheduler MCP."""

import logging

from fastmcp import FastMCP

from ..fastmcp_compat import (
    get_declared_names,
    get_registered_names,
    set_skipped_tools,
)

logger = logging.getLogger(__name__)

# ---------------------------------------------------------------------------
# 工具裁剪
#
# MCP 客户端会把全部工具塞进模型上下文，工具越多越容易选错。这里按
# “保留核心链路”的原则裁掉四类工具：
#   1. 同一接口的重复实现（保留早期手写版本：中文描述、snake_case 参数）
#   2. UI 表单校验、连接测试、缓存清理等辅助接口
#   3. 登录会话、令牌管理、收藏、云厂商/插件元数据等低频接口
#   4. 用户/租户/队列/集群/环境/Worker 组/任务组等系统管理接口
# 需要恢复某个工具时，把它从对应集合里删掉即可。
# ---------------------------------------------------------------------------

# 与 analysis_tools / analysis_tools_extra 中的 query_* 工具指向同一接口、
# 参数语义相同，仅命名不同。统一保留 query_* 版本。
_DUPLICATE_QUERY_TOOLS = {
    "get_project_list_paging",  # -> query_project_list_paging
    "get_projects_unauth_project",  # -> query_unauthorized_project
    "get_projects_project_with_authorized_level_list_paging",  # -> query_project_with_authorized_level_list_paging
    "get_projects_list_dependent",  # -> query_all_project_list_for_dependent
    "get_projects_authed_project",  # -> query_authorized_project
    "get_audit_operation_type_list",  # -> query_audit_operation_type_list
    "get_audit_model_type_list",  # -> query_audit_model_type_list
    "get_audit_log_list",  # -> query_audit_log_list_paging
}

# 与早期 create_* / update_* / delete_* 工具命中同一接口的 OpenAPI 生成版本。
_DUPLICATE_WRITE_TOOLS = {
    "write_create_project",
    "write_update_project",
    "write_delete_project",
    "write_create_data_source",
    "write_update_data_source",
    "write_delete_data_source",
    "write_create_token",
    "write_update_token",
    "write_del_access_token_by_id",
    "write_generate_token",
    "write_connect_data_source",
    "write_create_namespace",
    "write_del_namespace_by_id",
    "write_verify_namespace",
    "write_verify_task_can_delete",
    "write_create_process_task_relation",
    "write_delete_task_process_relation",
    "write_delete_downstream_relation",
    "write_delete_upstream_relation",
    "write_delete_edge",
    "write_create_project_parameter",
    "write_update_project_parameter",
    "write_delete_project_parameters_by_code",
    "write_batch_delete_project_parameters_by_codes",
    "write_enable_project_preference",
    "write_update_project_preference",
    "write_assign_worker_groups",
    "write_save_worker_group",
    "write_delete_worker_group_by_id",
}

# UI 表单校验、连接测试、调度预览、缓存清理等辅助接口。
_UI_HELPER_TOOLS = {
    "verify_datasource_name",
    "get_datasources_connect_test",
    "verify_alert_group_name",
    "verify_alert_instance_name",
    "write_verify_cluster",
    "write_verify_environment",
    "write_verify_queue",
    "write_start_check_process_definition",
    "write_preview_schedule",
    "write_test_send_alert_plugin_instance",
    "write_remove_task_instance_cache",
    "create_k8s_namespace_verify",
    "create_projects_lineages_tasks_verify_delete",
}

# 登录 / 注册 / 登出等会话接口；MCP 使用 Token 认证，无需这些工具。
_SESSION_TOOLS = {
    "write_login",
    "write_sign_out",
    "write_clear_cookie_session_id",
    "write_register_user",
    "write_activate_user",
    "write_batch_activate_user",
}

# 安全令牌管理属于 MCP 自身的元操作，不通过工具暴露。
_TOKEN_TOOLS = {
    "create_access_tokens",
    "create_access_tokens_generate",
    "delete_access_tokens",
    "get_access_tokens",
    "get_access_tokens_user",
    "update_access_tokens",
}

# 收藏、云厂商/插件元数据、流式任务等低频接口。
_LOW_USE_TOOLS = {
    "write_add_fav_task",
    "write_delete_fav_task",
    "list_azure_datafactory_factories",
    "list_azure_datafactory_pipelines",
    "list_azure_datafactory_resourcegroups",
    "list_dynamic_task_categories",
    "list_dynamic_task_types",
    "get_ui_plugins",
    "get_ui_plugins_by_type",
    "write_delete_data_transfer_data",
    "write_task_save_point",
    "write_start_stream_task_instance",
}

# 系统管理：用户、租户、队列、集群、环境、Worker 组、任务组。
# 这些操作通常在 DolphinScheduler 控制台完成，AI 调用频率很低。
_ADMIN_TOOLS = {
    "write_create_user",
    "write_update_user",
    "write_del_user_by_id",
    "write_create_tenant",
    "write_update_tenant",
    "write_delete_tenant_by_id",
    "query_queue_list",
    "query_queue_list_paging",
    "write_create_queue",
    "write_update_queue",
    "write_delete_queue_by_id",
    "write_create_cluster",
    "write_update_cluster",
    "write_delete_cluster",
    "write_create_environment",
    "write_update_environment",
    "write_delete_environment",
    "create_worker_groups",
    "delete_worker_groups",
    "get_all_worker_groups",
    "get_worker_address_list",
    "get_worker_groups",
    "create_projects_worker_group",
    "get_project_worker_group",
    "query_all_task_group",
    "query_task_group_by_project",
    "query_task_group_by_status",
    "query_task_group_queues_by_group_id",
    "write_create_task_group",
    "write_update_task_group",
    "write_start_task_group",
    "write_close_task_group",
}

# 授权/回收权限：通过 Token 直接改权限的场景很少，保留查询类工具即可。
_PERMISSION_TOOLS = {
    "write_grant_data_source",
    "write_grant_namespace",
    "write_grant_project",
    "write_grant_project_by_code",
    "write_grant_project_with_read_perm",
    "write_grant_udf_func",
    "write_revoke_project",
    "write_revoke_project_by_id",
}

# 偏配置的能力：K8s 命名空间、UDF、数据质量、项目参数/偏好。
_CONFIG_TOOLS = {
    "create_k8s_namespace",
    "delete_k8s_namespace",
    "get_authorized_k8s_namespaces",
    "get_available_k8s_namespaces",
    "get_k8s_namespace",
    "get_unauthorized_k8s_namespaces",
    "write_create_udf_func",
    "write_update_udf_func",
    "write_delete_udf_func",
    "get_data_quality_datasource_options",
    "get_data_quality_rule_form_create_json",
    "query_data_quality_result_list_paging",
    "query_data_quality_rule_list",
    "query_data_quality_rule_list_paging",
    # 项目参数的查询工具保留：分析工作流参数来源时需要
    "create_projects_project_parameter",
    "create_projects_project_parameter_batch_delete",
    "create_projects_project_parameter_delete",
    "update_projects_project_parameter",
    "create_projects_project_preference",
    "get_project_preference",
    "update_projects_project_preference",
}

# 告警配置写入；保留告警查询，便于分析告警组和插件状态。
_ALERT_WRITE_TOOLS = {
    "write_create_alert_group",
    "write_update_alert_group_by_id",
    "write_delete_alert_group_by_id",
    "write_query_alert_group_by_id",
    "write_create_alert_plugin_instance",
    "write_update_alert_plugin_instance_by_id",
    "write_delete_alert_plugin_instance",
}

SKIP_TOOLS = (
    _DUPLICATE_QUERY_TOOLS
    | _DUPLICATE_WRITE_TOOLS
    | _UI_HELPER_TOOLS
    | _SESSION_TOOLS
    | _TOKEN_TOOLS
    | _LOW_USE_TOOLS
    | _ADMIN_TOOLS
    | _PERMISSION_TOOLS
    | _CONFIG_TOOLS
    | _ALERT_WRITE_TOOLS
)

# Import registration functions for each tool module
from .azure_data_factory_tools import register_azure_data_factory_tools
from .dynamic_task_type_tools import register_dynamic_task_type_tools
from .k8s_namespace_tools import register_k8s_namespace_tools
from .project_worker_group_tools import register_project_worker_group_tools
from .ui_plugin_tools import register_ui_plugin_tools
from .worker_group_tools import register_worker_group_tools
from .project_tools import register_project_tools
from .datasource_tools import register_datasource_tools
from .project_parameter_tools import register_project_parameter_tools
from .lineage_tools import register_lineage_tools
from .audit_log_tools import register_audit_log_tools
from .access_token_tools import register_access_token_tools
from .project_preference_tools import register_project_preference_tools
from .environment_check_tools import register_environment_check_tools
from .environment_update_tools import register_environment_update_tools
from .process_task_relation_tools import register_process_task_relation_tools
from .analysis_tools import register_analysis_tools
from .analysis_tools_extra import register_analysis_tools_extra
from .execution_tools import register_execution_tools
from .dag_tools import register_dag_tools
from .ops_tools import register_ops_tools
from .write_tools import register_write_tools

# The all_tools list is no longer used since we now rely on registration functions
all_tools = []


def register_all_tools(mcp: FastMCP) -> int:
    """Register all available tools with the FastMCP instance.

    Args:
        mcp: The FastMCP instance to register tools with.

    Returns:
        Number of tools actually registered.
    """
    set_skipped_tools(SKIP_TOOLS)

    # Register Cloud-related Tools (e.g., Azure Data Factory)
    register_azure_data_factory_tools(mcp)

    # Register Dynamic Task Type Tools
    register_dynamic_task_type_tools(mcp)

    # Register Kubernetes Namespace Tools
    register_k8s_namespace_tools(mcp)

    # Register Project Worker Group Tools
    register_project_worker_group_tools(mcp)

    # Register UI Plugin Tools
    register_ui_plugin_tools(mcp)

    # Register Worker Group Tools
    register_worker_group_tools(mcp)

    # Register Project Management Tools
    register_project_tools(mcp)

    # Register Datasource Management Tools
    register_datasource_tools(mcp)

    # Register Project Parameter Tools
    register_project_parameter_tools(mcp)

    # Register Data Lineage Tools
    register_lineage_tools(mcp)

    # Register Audit Log Tools
    register_audit_log_tools(mcp)

    # Register Access Token Tools
    register_access_token_tools(mcp)

    # Register Project Preference Tools
    register_project_preference_tools(mcp)

    # Register Environment Check Tools
    register_environment_check_tools(mcp)

    # Register Environment Update Tools
    register_environment_update_tools(mcp)

    # Register Process-Task Relation Tools
    register_process_task_relation_tools(mcp)

    # Register Project Analysis Query Tools
    register_analysis_tools(mcp)
    register_analysis_tools_extra(mcp)
    register_execution_tools(mcp)
    register_dag_tools(mcp)
    register_ops_tools(mcp)
    register_write_tools(mcp)

    stale = SKIP_TOOLS - get_declared_names()
    if stale:
        logger.warning(
            "SKIP_TOOLS contains names with no matching tool: %s", sorted(stale)
        )

    return len(get_registered_names())


__all__ = ["all_tools", "register_all_tools", "SKIP_TOOLS"]
