from typing import Any

FILE_MAP_READ: int
FILE_MAP_ALL_ACCESS: int
PAGE_READWRITE: int
INVALID_HANDLE_VALUE: int
kernel32: Any
CreateFileMappingW: Any
OpenFileMappingW: Any
MapViewOfFile: Any
UnmapViewOfFile: Any
CloseHandle: Any
GetLastError: Any
FormatMessageW: Any
FORMAT_MESSAGE_FROM_SYSTEM: int
FORMAT_MESSAGE_ALLOCATE_BUFFER: int
FORMAT_MESSAGE_IGNORE_INSERTS: int
ERROR_ALREADY_EXISTS: int

def get_error_string(error_code: Any) -> Any: ...

class WindowsSharedMemory:
    name: Any
    size: Any

    def __init__(
        self, name: Any, create: bool = True, size: Any | None = None
    ) -> None: ...
    @property
    def buf(self) -> Any: ...
    def close(self) -> Any: ...
    def unlink(self) -> Any: ...
    def __del__(self) -> Any: ...

def create_shared_memory(name: Any, size: Any) -> Any: ...
def open_shared_memory(name: Any, size: Any | None = None) -> Any: ...
def unlink_shared_memory(name: Any) -> Any: ...
def cleanup_all_shared_memory() -> Any: ...
def get_shared_memory_info(name: Any) -> Any: ...
def reconstruct_shared_memory(name: Any, dims: Any, dtype: Any) -> Any: ...
