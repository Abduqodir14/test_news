from enum import Enum
from typing import Any
from pydantic import BaseModel


class HttpMethod(str, Enum):
    GET = "GET"
    POST = "POST"
    PUT = "PUT"
    DELETE = "DELETE"
    PATCH = "PATCH"
    OPTIONS = "OPTIONS"
    HEAD = "HEAD"


class ParamLocation(str, Enum):
    """Parameter location enumeration"""
    QUERY = "query"
    PATH = "path"
    HEADER = "header"
    BODY = "body"
    FORM = "form"


class ParameterDefinition(BaseModel):
    """Parameter definition schema"""
    name: str
    data_type: str
    description: str
    is_optional: bool = False
    location: ParamLocation


class EndpointParameters(BaseModel):
    """Endpoint parameters schema"""
    type: str = "object"
    properties: dict[str, Any] = {}
    required: list[str] = []
    additionalProperties: bool = False


class EndpointConfig(BaseModel):
    """Endpoint configuration schema"""
    name: str
    description: str
    path: str
    method: HttpMethod
    parameter_definitions: list[ParameterDefinition]
    parameters: EndpointParameters | dict[str, Any]
