from collections.abc import Callable, Sequence

import numpy as np
from optype import numpy as onp

from .. import units
from ..array import SimArray
from ..family import Family
from ..filt import Filter
from .simsnap import SimSnap

type _Slice = slice[int | None, int | None, int | None]
type _Indices = onp.AnyIntegerArray | Sequence[int] | tuple[onp.AnyIntegerArray]
type _Selection = _Indices | Filter
type _DerivedArrayFn = Callable[
    [SimSnap], SimArray[np.generic] | onp.ArrayND[np.generic]
]

class ExposedBaseSnapshotMixin:
    base: SimSnap

    def __init__(self, base: SimSnap, *args: object, **kwargs: object) -> None: ...

class SubSnapBase(SimSnap):
    def __init__(self, base: SimSnap) -> None: ...
    def __delitem__(self, name: str) -> None: ...
    def keys(self) -> list[str]: ...
    def loadable_keys(self, fam: Family | None = None) -> list[str]: ...
    def derivable_keys(self) -> list[str]: ...
    def infer_original_units(
        self, dimensions: units.UnitBase | str | int | float
    ) -> units.UnitBase: ...
    def write_array(
        self,
        array_name: str,
        fam: Family | str | Sequence[Family | str] | None = None,
        overwrite: bool = False,
        **kwargs: object,
    ) -> None: ...
    def family_keys(self, fam: Family | None = None) -> list[str]: ...
    def physical_units(
        self,
        distance: str = "kpc",
        velocity: str = "km s^-1",
        mass: str = "Msol",
        persistent: bool = True,
        convert_parent: bool = True,
    ) -> None: ...
    def is_derived_array(self, name: str, fam: Family | None = None) -> bool: ...
    def find_deriving_function(self, name: str) -> _DerivedArrayFn | None: ...
    def unlink_array(self, name: str) -> None: ...
    def get_index_list(
        self,
        relative_to: SimSnap,
        of_particles: onp.Array1D[np.int64] | None = None,
    ) -> onp.Array1D[np.int64]: ...

class SubSnap(ExposedBaseSnapshotMixin, SubSnapBase):
    def __init__(self, base: SimSnap, _slice: _Slice) -> None: ...

class IndexingViewMixin:
    def __init__(self, *args: object, **kwargs: object) -> None: ...

class IndexedSubSnap(IndexingViewMixin, ExposedBaseSnapshotMixin, SubSnapBase):
    def __init__(
        self,
        base: SimSnap,
        index_array: _Selection | None = None,
        iord_array: _Indices | None = None,
        *args: object,
        **kwargs: object,
    ) -> None: ...

class FamilySubSnap(SubSnap):
    def __init__(self, base: SimSnap, fam: Family) -> None: ...
    def __delitem__(self, name: str) -> None: ...
    def keys(self) -> list[str]: ...
    def family_keys(self, fam: Family | None = None) -> list[str]: ...
