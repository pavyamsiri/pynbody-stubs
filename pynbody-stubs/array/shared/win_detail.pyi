import ctypes
from typing import Protocol, TypedDict

from numpy import typing as npt

type _Buffer = ctypes.Array[ctypes.c_char]

class _WindowsFunction(Protocol):
    def __call__(self, *args: object) -> int: ...

class _SharedMemoryInfo(TypedDict):
    memory: WindowsSharedMemory
    size: int

FILE_MAP_READ: int
FILE_MAP_ALL_ACCESS: int
PAGE_READWRITE: int
INVALID_HANDLE_VALUE: int
kernel32: object
CreateFileMappingW: _WindowsFunction
OpenFileMappingW: _WindowsFunction
MapViewOfFile: _WindowsFunction
UnmapViewOfFile: _WindowsFunction
CloseHandle: _WindowsFunction
GetLastError: _WindowsFunction
FormatMessageW: _WindowsFunction
FORMAT_MESSAGE_FROM_SYSTEM: int
FORMAT_MESSAGE_ALLOCATE_BUFFER: int
FORMAT_MESSAGE_IGNORE_INSERTS: int
ERROR_ALREADY_EXISTS: int

def get_error_string(error_code: int) -> str: ...

class WindowsSharedMemory:
    name: str
    size: int | None

    def __init__(
        self, name: str, create: bool = True, size: int | None = None
    ) -> None: ...
    @property
    def buf(self) -> _Buffer: ...
    def close(self) -> None: ...
    def unlink(self) -> None: ...
    def __del__(self) -> None: ...

def create_shared_memory(name: str, size: int) -> _Buffer: ...
def open_shared_memory(name: str, size: int | None = None) -> _Buffer: ...
def unlink_shared_memory(name: str) -> None: ...
def cleanup_all_shared_memory() -> None: ...
def get_shared_memory_info(name: str) -> _SharedMemoryInfo | None: ...
def reconstruct_shared_memory(
    name: str, dims: int | tuple[int, ...], dtype: npt.DTypeLike
) -> _Buffer: ...
