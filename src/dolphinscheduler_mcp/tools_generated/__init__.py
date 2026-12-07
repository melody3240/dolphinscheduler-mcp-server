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

# 这些工具与 analysis_tools / analysis_tools_extra 中的 query_* 工具指向同一接口、
# 参数语义相同，仅命名不同。统一保留 query_* 版本，避免工具列表出现重复能力。
# 若工具改名导致名单过期，register_all_tools 会给出警告，不会静默丢工具。
SKIP_TOOLS = {
    "get_project_list_paging",  # -> query_project_list_paging
    "get_projects_unauth_project",  # -> query_unauthorized_project
    "get_projects_project_with_authorized_level_list_paging",  # -> query_project_with_authorized_level_list_paging
    "get_projects_list_dependent",  # -> query_all_project_list_for_dependent
    "get_projects_authed_project",  # -> query_authorized_project
    "get_audit_operation_type_list",  # -> query_audit_operation_type_list
    "get_audit_model_type_list",  # -> query_audit_model_type_list
    "get_audit_log_list",  # -> query_audit_log_list_paging
}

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
