"""Register class-based tools with FastMCP 4.x."""

import inspect
import logging
import re
from typing import Annotated, Any, Dict, Type, TypeVar

from pydantic import Field

from fastmcp import FastMCP

T = TypeVar("T", bound="FastMCPTool")

_DUPLICATE_TOOLS = {
    "get_project_list_paging",
    "get_projects_unauth_project",
    "get_projects_project_with_authorized_level_list_paging",
    "get_projects_list_dependent",
    "get_projects_authed_project",
    "get_audit_operation_type_list",
    "get_audit_model_type_list",
    "get_audit_log_list",
}

_TYPE_MAP: Dict[str, Any] = {
    "string": str,
    "integer": int,
    "number": float,
    "boolean": bool,
    "array": list,
    "object": dict,
}


class FastMCPTool:
    """Base class that adapts existing tool classes to the FastMCP decorator API."""

    name: str
    description: str
    is_async: bool = True
    schema: Dict[str, Any]

    def __init__(self, mcp: FastMCP):
        self.mcp = mcp
        self.logger = logging.getLogger(self.__class__.__name__)
        self._register()

    def _register(self) -> None:
        if self.name.startswith(("create", "delete", "update")):
            return
        if self.name in _DUPLICATE_TOOLS:
            return
        if not hasattr(self, "_run"):
            raise NotImplementedError(
                f"Tool {self.__class__.__name__} must implement _run"
            )

        schema = getattr(self, "schema", None) or {}
        properties = schema.get("properties", {})
        required = set(schema.get("required", []))
        param_order = list(properties.keys())

        run_method = getattr(self, "_run")
        source = inspect.getsource(run_method)
        match = re.search(r'client\.request\(\s*["\'](\w+)["\']', source)
        if match and match.group(1).upper() != "GET":
            return

        run_params = [
            p.name
            for p in inspect.signature(run_method).parameters.values()
            if p.name != "self"
        ]
        if param_order != run_params:
            raise ValueError(
                f"Tool {self.name}: schema properties {param_order} do not match "
                f"_run signature {run_params}"
            )

        annotations: Dict[str, Any] = {}
        parameters = []
        for name, prop in properties.items():
            base_type = _TYPE_MAP.get(prop.get("type"), str)
            description = prop.get("description")
            annotation = (
                Annotated[base_type, Field(description=description)]
                if description
                else base_type
            )
            annotations[name] = annotation
            if name in required:
                parameters.append(
                    inspect.Parameter(
                        name, inspect.Parameter.KEYWORD_ONLY, annotation=annotation
                    )
                )
            else:
                parameters.append(
                    inspect.Parameter(
                        name,
                        inspect.Parameter.KEYWORD_ONLY,
                        default=None,
                        annotation=annotation,
                    )
                )

        async def tool_fn(**kwargs: Any) -> Any:
            return await self._run(**{name: kwargs.get(name) for name in param_order})

        tool_fn.__name__ = self.name
        tool_fn.__qualname__ = self.name
        tool_fn.__doc__ = self.description
        tool_fn.__annotations__ = annotations
        tool_fn.__signature__ = inspect.Signature(parameters)

        self.mcp.tool(name=self.name, description=self.description)(tool_fn)

    @classmethod
    def register(cls: Type[T], mcp: FastMCP) -> T:
        """Instantiate the tool and register it with the MCP server."""
        return cls(mcp)


def register_tool_class(mcp: FastMCP, tool_class: Type[FastMCPTool]) -> FastMCPTool:
    """Register a tool class with the MCP instance."""
    return tool_class.register(mcp)
