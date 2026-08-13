import decimal
import fractions
import pathlib
from collections.abc import Callable, Iterable, Sequence
from io import IOBase
from numbers import Rational
from types import TracebackType
from typing import Literal, Protocol, overload, runtime_checkable

import numpy as np
import optype as opt
from optype import numpy as onp

from . import indexing_tricks, iter_subclasses

__all__: list[str] = [
    "ExecutionControl",
    "SettingControl",
    "arrays_are_same",
    "binary_search",
    "bisect",
    "cutgz",
    "deprecated",
    "equipartition",
    "find_boundaries",
    "fractions",
    "gamma_inc",
    "grid_gen",
    "indexing_tricks",
    "is_sorted",
    "iter_subclasses",
    "open_",
    "random_rotation_matrix",
    "rational_matrix_inv",
    "set_array_if_not_same",
    "sum",
    "sum_if_gt",
    "sum_if_lt",
    "thread_map",
]

type _IndexType = (
    opt.CanIndex
    | slice[int | None, int | None, int | None]
    | onp.AnyIntegerArray
    | onp.AnyBoolArray
    | Sequence[int]
)

@runtime_checkable
class _HasUnits(Protocol):
    units: object

@runtime_checkable
class _HasStrides(Protocol):
    strides: tuple[int, ...]

class _ArrayInteropLike(onp.HasArrayInterface, _HasStrides, Protocol): ...
class _ArrayInteropLikeWithUnits(_ArrayInteropLike, _HasUnits, Protocol): ...
class _MutableArrayInteropLike(
    _ArrayInteropLike,
    opt.CanGetitem[_IndexType, onp.AnyArray | opt.CanIndex],
    opt.CanSetitem[_IndexType, _ArrayInteropLikeWithUnits],
    Protocol,
): ...

type _FractionLike = (
    opt.CanIndex | float | decimal.Decimal | str | fractions.Fraction | Rational
)
type _MatrixRow = opt.CanSequence[opt.CanIndex, _FractionLike]
type _Matrix = opt.CanSequence[opt.CanIndex, _MatrixRow]

def open_(
    filename: str | pathlib.Path, *args: object, **kwargs: dict[str, object]
) -> IOBase: ...
def cutgz(x: str | pathlib.Path) -> str: ...
def arrays_are_same(a1: object, a2: object) -> bool: ...
def set_array_if_not_same(
    a_store: _MutableArrayInteropLike,
    a_in: _ArrayInteropLikeWithUnits,
    index: _IndexType | None = None,
) -> None: ...
def equipartition[SCT: np.floating](
    ar: onp.Array1D[SCT],
    nbins: int,
    vmin: float | None = None,
    vmax: float | None = None,
) -> onp.Array1D[SCT]: ...
def bisect(
    left: float,
    right: float,
    f: Callable[[float], float],
    epsilon: float | None = None,
    eta: float = 0,
    niter_max: int = 200,
) -> float: ...
def rational_matrix_inv(matrix: _Matrix) -> onp.Array2D[np.object_]: ...
def random_rotation_matrix() -> onp.Array2D[np.float64]: ...

class ExecutionControl:
    def __init__(self) -> None: ...
    def __enter__(self) -> None: ...
    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_value: BaseException | None,
        traceback: TracebackType | None,
        /,
    ) -> None: ...
    def __bool__(self) -> bool: ...

class SettingControl:
    def __init__(
        self, dictionary: dict[str, object], key: str, value: object
    ) -> None: ...
    def __enter__(self) -> None: ...
    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_value: BaseException | None,
        traceback: TracebackType | None,
        /,
    ) -> None: ...

def gamma_inc(a: float, z: complex, eps: float = 3.0e-7) -> complex: ...

### Thread map overloads begin

@overload
def thread_map[T1, R](func: Callable[[T1], R], arg1: Iterable[T1], /) -> list[R]: ...
@overload
def thread_map[T1, T2, R](
    func: Callable[[T1, T2], R], arg1: Iterable[T1], arg2: Iterable[T2], /
) -> list[R]: ...
@overload
def thread_map[T1, T2, T3, R](
    func: Callable[[T1, T2, T3], R],
    arg1: Iterable[T1],
    arg2: Iterable[T2],
    arg3: Iterable[T3],
    /,
) -> list[R]: ...
@overload
def thread_map[R](func: Callable[..., R], *args: Iterable[object]) -> list[R]: ...

### Thread map overloads end

### deprecated begin

class _Decorator(Protocol):
    def __call__[**P, R](self, func: Callable[P, R]) -> Callable[P, R]: ...

@overload
def deprecated[**P, R](
    func: Callable[P, R], message: str | None = None
) -> Callable[P, R]: ...
@overload
def deprecated(func: str, message: None = None) -> _Decorator: ...
def deprecated(
    func: Callable[..., object] | str, message: str | None = None
) -> Callable[..., object] | _Decorator: ...

### deprecated end

type _IndicesOrSlice = (
    slice[int | None, int | None, int | None] | onp.AnyIntegerArray | Sequence[int]
)

def grid_gen(
    indices_or_slice: _IndicesOrSlice,
    nx: opt.CanIndex,
    ny: opt.CanIndex,
    nz: opt.CanIndex,
    pos: onp.Array2D[np.float64] | None = None,
) -> onp.Array2D[np.float64]: ...
def is_sorted(
    A: onp.Array1D[np.float32 | np.float64 | np.int32 | np.int64],
) -> Literal[-1, 0, 1]: ...
def binary_search[
    T1: np.float32 | np.float64,
    T2: np.float32 | np.float64,
    T3: np.float32 | np.float64,
](
    a: onp.Array1D[T1],
    b: onp.Array1D[T2],
    sorter: onp.Array1D[T3],
    num_threads: int = -1,
) -> onp.Array1D[T1]: ...
def find_boundaries[T: np.float32 | np.float64](
    ordered: onp.Array1D[T],
) -> onp.Array1D[T]: ...
def sum[T: np.float32 | np.float64](ar: onp.Array1D[T]) -> T: ...
def sum_if_lt[T1: np.float32 | np.float64, T2: np.float32 | np.float64](
    ar: onp.Array1D[T1], cmp_ar: onp.Array1D[T2], cmp_ar_val: opt.CanFloat
) -> T1: ...
def sum_if_gt[T1: np.float32 | np.float64, T2: np.float32 | np.float64](
    ar: onp.Array1D[T1], cmp_ar: onp.Array1D[T2], cmp_ar_val: opt.CanFloat
) -> T1: ...
