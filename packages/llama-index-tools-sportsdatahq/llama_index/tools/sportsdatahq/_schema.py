"""Turn a tool's JSON Schema properties into a pydantic model."""
from __future__ import annotations

from typing import Any, Dict, List, Literal, Optional, Tuple, Type, Union

from pydantic import BaseModel, ConfigDict, Field, create_model

_SCALARS: Dict[str, Any] = {"string": str, "integer": int, "number": float, "boolean": bool}


def _py_type(prop: Dict[str, Any]) -> Any:
    if "enum" in prop and prop["enum"]:
        return Literal[tuple(prop["enum"])]  # type: ignore[valid-type]
    kind = prop.get("type", "string")
    if isinstance(kind, list):
        members = tuple(_py_type({**prop, "type": k}) for k in kind if k != "null")
        return Union[members] if len(members) > 1 else members[0]  # type: ignore[return-value]
    if kind == "array":
        return List[_py_type(prop.get("items", {}))]  # type: ignore[misc]
    if kind == "object":
        return Dict[str, Any]
    return _SCALARS.get(kind, Any)


def build_args_model(name: str, properties: Dict[str, Dict[str, Any]], required: List[str]) -> Type[BaseModel]:
    """A pydantic model with one field per tool argument, keeping the API's own argument names."""
    fields: Dict[str, Tuple[Any, Any]] = {}
    for arg, prop in properties.items():
        annotation = _py_type(prop)
        description = prop.get("description", "")
        if arg in required:
            fields[arg] = (annotation, Field(..., description=description))
        else:
            fields[arg] = (Optional[annotation], Field(None, description=description))
    return create_model(name, __config__=ConfigDict(extra="forbid"), **fields)  # type: ignore[call-overload]
