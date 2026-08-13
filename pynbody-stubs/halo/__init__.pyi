from collections.abc import Iterator, Sequence
from logging import Logger
from typing import overload

import numpy as np
from optype import numpy as onp

from ..array import SimArray
from ..family import Family
from ..snapshot import SimSnap
from ..snapshot.subsnap import IndexedSubSnap
from ..snapshot.util import ContainerWithPhysicalUnitsOption
from ..util import iter_subclasses
from . import adaptahop as adaptahop
from . import ahf as ahf
from . import hbtplus as hbtplus
from . import hop as hop
from . import number_array as number_array
from . import rockstar as rockstar
from . import subfind as subfind
from . import subfindhdf as subfindhdf
from . import velociraptor as velociraptor
from .details.iord_mapping import (
    make_iord_to_offset_mapper as make_iord_to_offset_mapper,
)
from .details.number_mapping import HaloNumberMapper as HaloNumberMapper
from .details.number_mapping import (
    MonotonicHaloNumberMapper as MonotonicHaloNumberMapper,
)
from .details.number_mapping import (
    create_halo_number_mapper as create_halo_number_mapper,
)
from .details.particle_indices import HaloParticleIndices as HaloParticleIndices
from .subhalo_catalogue import SubhaloCatalogue as SubhaloCatalogue

type _Properties = dict[str, object]
type _GroupArray = onp.AnyIntegerArray | SimArray[np.integer]

logger: Logger

class DummyHalo(ContainerWithPhysicalUnitsOption):
    properties: _Properties

    def __init__(self) -> None: ...
    def physical_units(
        self,
        distance: str = "kpc",
        velocity: str = "km s^-1",
        mass: str = "Msol",
        persistent: bool = True,
        convert_parent: bool = True,
    ) -> None: ...

class Halo(IndexedSubSnap):
    properties: _Properties

    def __init__(
        self,
        halo_number: int,
        properties: _Properties,
        halo_catalogue: HaloCatalogue,
        base: SimSnap,
        index_array: onp.AnyIntegerArray,
    ) -> None: ...
    @property
    def sub(self) -> SubhaloCatalogue: ...
    @property
    def subhalos(self) -> SubhaloCatalogue: ...
    def physical_units(
        self,
        distance: str = "kpc",
        velocity: str = "km s^-1",
        mass: str = "Msol",
        persistent: bool = True,
        convert_parent: bool = True,
    ) -> None: ...

class HaloCatalogue(
    ContainerWithPhysicalUnitsOption, iter_subclasses.IterableSubclasses
):
    number_mapper: HaloNumberMapper

    def __init__(self, sim: SimSnap, number_mapper: HaloNumberMapper) -> None: ...
    def load_all(self) -> None: ...
    def precalculate(self) -> None: ...
    def get_properties_one_halo(self, halo_number: int) -> _Properties: ...
    def get_properties_all_halos(
        self, with_units: bool = True
    ) -> dict[str, onp.ArrayND | SimArray[np.generic]]: ...
    def get_dummy_halo(self, halo_number: int) -> DummyHalo: ...
    def __len__(self) -> int: ...
    def __iter__(self) -> Iterator[Halo]: ...
    def keys(self) -> onp.AnyIntegerArray: ...
    @overload
    def __getitem__(self, item: int | np.integer) -> Halo: ...
    @overload
    def __getitem__(
        self, item: slice | Sequence[int] | onp.AnyIntegerArray
    ) -> SubhaloCatalogue: ...
    @property
    def base(self) -> SimSnap: ...
    def contains(self, halo_number: int) -> bool: ...
    def __contains__(self, halo_number: object) -> bool: ...
    def get_group_array(
        self,
        family: Family | str | None = None,
        use_index: bool = False,
        fill_value: int = -1,
    ) -> _GroupArray: ...
    def load_copy(self, halo_number: int) -> SimSnap: ...
    def physical_units(
        self,
        distance: str = "kpc",
        velocity: str = "km s^-1",
        mass: str = "Msol",
        persistent: bool = True,
        convert_parent: bool = False,
    ) -> None: ...
