from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class CreateGroupRequest(_message.Message):
    __slots__ = ("name",)
    NAME_FIELD_NUMBER: _ClassVar[int]
    name: str
    def __init__(self, name: _Optional[str] = ...) -> None: ...

class CreateGroupResponse(_message.Message):
    __slots__ = ("name", "success", "error")
    NAME_FIELD_NUMBER: _ClassVar[int]
    SUCCESS_FIELD_NUMBER: _ClassVar[int]
    ERROR_FIELD_NUMBER: _ClassVar[int]
    name: str
    success: bool
    error: str
    def __init__(self, name: _Optional[str] = ..., success: bool = ..., error: _Optional[str] = ...) -> None: ...

class GetGroupRequest(_message.Message):
    __slots__ = ("name",)
    NAME_FIELD_NUMBER: _ClassVar[int]
    name: str
    def __init__(self, name: _Optional[str] = ...) -> None: ...

class Router(_message.Message):
    __slots__ = ("name", "rancid_type", "state", "comment")
    NAME_FIELD_NUMBER: _ClassVar[int]
    RANCID_TYPE_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    COMMENT_FIELD_NUMBER: _ClassVar[int]
    name: str
    rancid_type: str
    state: str
    comment: str
    def __init__(self, name: _Optional[str] = ..., rancid_type: _Optional[str] = ..., state: _Optional[str] = ..., comment: _Optional[str] = ...) -> None: ...

class GetGroupResponse(_message.Message):
    __slots__ = ("name", "routers")
    NAME_FIELD_NUMBER: _ClassVar[int]
    ROUTERS_FIELD_NUMBER: _ClassVar[int]
    name: str
    routers: _containers.RepeatedCompositeFieldContainer[Router]
    def __init__(self, name: _Optional[str] = ..., routers: _Optional[_Iterable[_Union[Router, _Mapping]]] = ...) -> None: ...

class DeleteGroupRequest(_message.Message):
    __slots__ = ("name",)
    NAME_FIELD_NUMBER: _ClassVar[int]
    name: str
    def __init__(self, name: _Optional[str] = ...) -> None: ...

class DeleteGroupResponse(_message.Message):
    __slots__ = ("name", "success")
    NAME_FIELD_NUMBER: _ClassVar[int]
    SUCCESS_FIELD_NUMBER: _ClassVar[int]
    name: str
    success: bool
    def __init__(self, name: _Optional[str] = ..., success: bool = ...) -> None: ...

class AddRouterRequest(_message.Message):
    __slots__ = ("group_name", "router")
    GROUP_NAME_FIELD_NUMBER: _ClassVar[int]
    ROUTER_FIELD_NUMBER: _ClassVar[int]
    group_name: str
    router: Router
    def __init__(self, group_name: _Optional[str] = ..., router: _Optional[_Union[Router, _Mapping]] = ...) -> None: ...

class AddRouterResponse(_message.Message):
    __slots__ = ("group_name", "success", "router")
    GROUP_NAME_FIELD_NUMBER: _ClassVar[int]
    SUCCESS_FIELD_NUMBER: _ClassVar[int]
    ROUTER_FIELD_NUMBER: _ClassVar[int]
    group_name: str
    success: bool
    router: Router
    def __init__(self, group_name: _Optional[str] = ..., success: bool = ..., router: _Optional[_Union[Router, _Mapping]] = ...) -> None: ...

class DeleteRouterRequest(_message.Message):
    __slots__ = ("name", "group_name")
    NAME_FIELD_NUMBER: _ClassVar[int]
    GROUP_NAME_FIELD_NUMBER: _ClassVar[int]
    name: str
    group_name: str
    def __init__(self, name: _Optional[str] = ..., group_name: _Optional[str] = ...) -> None: ...

class DeleteRouterResponse(_message.Message):
    __slots__ = ("name", "group_name", "success")
    NAME_FIELD_NUMBER: _ClassVar[int]
    GROUP_NAME_FIELD_NUMBER: _ClassVar[int]
    SUCCESS_FIELD_NUMBER: _ClassVar[int]
    name: str
    group_name: str
    success: bool
    def __init__(self, name: _Optional[str] = ..., group_name: _Optional[str] = ..., success: bool = ...) -> None: ...

class UpdateRouterRequest(_message.Message):
    __slots__ = ("group_name", "router")
    GROUP_NAME_FIELD_NUMBER: _ClassVar[int]
    ROUTER_FIELD_NUMBER: _ClassVar[int]
    group_name: str
    router: Router
    def __init__(self, group_name: _Optional[str] = ..., router: _Optional[_Union[Router, _Mapping]] = ...) -> None: ...

class UpdateRouterResponse(_message.Message):
    __slots__ = ("group_name", "router", "success")
    GROUP_NAME_FIELD_NUMBER: _ClassVar[int]
    ROUTER_FIELD_NUMBER: _ClassVar[int]
    SUCCESS_FIELD_NUMBER: _ClassVar[int]
    group_name: str
    router: Router
    success: bool
    def __init__(self, group_name: _Optional[str] = ..., router: _Optional[_Union[Router, _Mapping]] = ..., success: bool = ...) -> None: ...
