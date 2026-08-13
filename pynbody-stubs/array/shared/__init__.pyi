from collections.abc import Callable, Iterable
from multiprocessing.pool import Pool
from typing import overload

import numpy as np

from .. import SimArray

__all__: list[str] = [
    "RemoteKeyboardInterrupt",
    "SharedArrayNotFound",
    "SharedMemorySimArray",
    "delete_dangling_shared_memory",
    "get_num_shared_arrays_owned",
    "make_shared_array",
    "pack",
    "remote_map",
    "shared_array_remote",
    "unpack",
]

class SharedArrayNotFound(OSError): ...
class SharedMemorySimArray[T: np.generic](SimArray[T]): ...

def make_shared_array[T: np.generic](
    dims: int | tuple[int, ...],
    dtype: np.dtype[T],
    zeros: bool = False,
    fname: str | None = None,
    create: bool = True,
    offset: int | None = None,
    strides: tuple[int, ...] | None = None,
    num_bytes: int | None = None,
) -> SharedMemorySimArray[T]: ...

### Remote map overloads begin

@overload
def remote_map[T1, R](
    pool: Pool, func: Callable[[T1], R], arg1: Iterable[T1], /
) -> list[R]: ...
@overload
def remote_map[T1, T2, R](
    pool: Pool, func: Callable[[T1, T2], R], arg1: Iterable[T1], arg2: Iterable[T2], /
) -> list[R]: ...
@overload
def remote_map[T1, T2, T3, R](
    pool: Pool,
    func: Callable[[T1, T2, T3], R],
    arg1: Iterable[T1],
    arg2: Iterable[T2],
    arg3: Iterable[T3],
    /,
) -> list[R]: ...
@overload
def remote_map[R](
    pool: Pool, func: Callable[..., R], *args: Iterable[object]
) -> list[R]: ...

### Remote map overloads end

def pack[T: np.generic](
    array: SimArray[T], transfer_ownership: bool = False
) -> object: ...
def unpack(array_description: object) -> SimArray[np.generic]: ...
def delete_dangling_shared_memory() -> None: ...
def get_num_shared_arrays_owned() -> int: ...

class RemoteKeyboardInterrupt(Exception): ...

def shared_array_remote[**P, R](
    fn: Callable[P, R],
) -> Callable[..., R]: ...
