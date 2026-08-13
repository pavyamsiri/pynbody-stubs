from collections.abc import Callable, Sequence
from types import EllipsisType
from typing import Any, Self, SupportsIndex, override

import numpy as np
from numpy import typing as npt
from optype import numpy as onp

from .. import family, units
from ..snapshot.simsnap import SimSnap

__all__: list[str] = [
    "IndexedSimArray",
    "SimArray",
    "array_factory",
    "shared",
]

type _ShapeLike = SupportsIndex | Sequence[SupportsIndex]
type _UnitConvertible = units.UnitBase | str | int | float
type _ToIndex = SupportsIndex | slice | EllipsisType | onp.AnyIntegerArray | None
type _ToIndices = _ToIndex | tuple[_ToIndex, ...]

class SimArray[T: np.generic](np.ndarray[tuple[Any, ...], np.dtype[T]]):
    @property
    def ancestor(self) -> SimArray[T]: ...
    @property
    def derived(self) -> bool: ...
    @derived.setter
    def derived(self, value: object) -> None: ...
    @override
    def __reduce__(self) -> tuple[object, tuple[object, ...], object]: ...
    @override
    def __setstate__(self, args: tuple[object, ...]) -> None: ...
    def __init__(
        self,
        data: npt.ArrayLike,
        units: str | units.UnitBase | None = None,
        sim: SimSnap | None = None,
        **kwargs: dict[str, object],
    ) -> None: ...
    def __new__(
        cls,
        data: npt.ArrayLike,
        units: str | units.UnitBase | None = None,
        sim: SimSnap | None = None,
        **kwargs: dict[str, object],
    ) -> Self: ...
    @staticmethod
    def ufunc_rule[**P](
        *for_ufuncs: Any,
    ) -> Callable[
        [Callable[P, units.UnitBase | tuple[units.UnitBase, tuple[Any, ...]]]],
        Callable[P, units.UnitBase | tuple[units.UnitBase, tuple[Any, ...]]],
    ]: ...
    @property
    def units(self) -> units.UnitBase: ...
    @units.setter
    def units(self, u: _UnitConvertible) -> None: ...
    @property
    def name(self) -> str | None: ...
    @property
    def sim(self) -> SimSnap | None: ...
    @sim.setter
    def sim(self, s: SimSnap) -> None: ...
    @property
    def family(self) -> family.Family | None: ...
    @family.setter
    def family(self, fam: family.Family) -> None: ...
    def conversion_context(self) -> dict[str, float]: ...
    def __setslice__(self, a: int, b: int, to: SimArray[T]) -> None: ...
    def abs(self, *args: object, **kwargs: dict[str, object]) -> SimArray[T]: ...
    def set_units_like(self, new_unit: _UnitConvertible) -> None: ...
    def set_default_units(self, quiet: bool = False) -> None: ...
    def in_original_units(self) -> SimArray[T]: ...
    def in_units(
        self, new_unit: _UnitConvertible, **context_overrides: dict[str, object]
    ) -> SimArray[T]: ...
    def convert_units(self, new_unit: _UnitConvertible) -> None: ...
    def write(self, **kwargs: dict[str, object]) -> None: ...

def array_factory[T: np.generic](
    dims: int | tuple[int, ...], dtype: np.dtype[T], zeros: bool, shared: bool
) -> SimArray[T]: ...
