"""Register class-based tools with FastMCP 4.x."""

import inspect
import logging
from typing import Annotated, Any, Dict, Type, TypeVar

from pydantic import Field

from fastmcp import FastMCP

T = TypeVar("T", bound="FastMCPTool")

logger = logging.getLogger(__name__)

# 由工具层设置的跳过名单与注册状态；适配层不决定具体跳过哪些工具
_skipped_tools: set[str] = set()
_declared_names: set[str] = set()
_registered_names: set[str] = set()


def set_skipped_tools(names: set[str]) -> None:
    """设置本次注册要跳过的工具名（由工具层决定）。"""
    global _skipped_tools
    _skipped_tools = set(names)


def get_declared_names() -> set[str]:
    """返回本次注册中声明过的全部工具名。"""
    return set(_declared_names)


def get_registered_names() -> set[str]:
    """返回本次注册中实际注册的工具名。"""
    return set(_registered_names)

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
        _declared_names.add(self.name)
        if self.name in _skipped_tools:
            logger.debug("Skipping tool %s (listed in skip set)", self.name)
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
        _registered_names.add(self.name)

    @classmethod
    def register(cls: Type[T], mcp: FastMCP) -> T:
        """Instantiate the tool and register it with the MCP server."""
        return cls(mcp)


def register_tool_class(mcp: FastMCP, tool_class: Type[FastMCPTool]) -> FastMCPTool:
    """Register a tool class with the MCP instance."""
    return tool_class.register(mcp)
