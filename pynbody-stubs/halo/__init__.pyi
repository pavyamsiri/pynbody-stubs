from collections.abc import Iterable
from typing import Any

from .. import snapshot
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

logger: Any

class DummyHalo(snapshot.util.ContainerWithPhysicalUnitsOption):
    properties: Any

    def __init__(self) -> None: ...
    def physical_units(self, *args: Any, **kwargs: Any) -> Any: ...

class Halo(snapshot.subsnap.IndexedSubSnap):
    properties: Any

    def __init__(
        self,
        halo_number: Any,
        properties: Any,
        halo_catalogue: Any,
        *args: Any,
        **kwa: Any,
    ) -> None: ...
    @property
    def sub(self) -> Any: ...
    @property
    def subhalos(self) -> SubhaloCatalogue: ...
    def physical_units(
        self,
        distance: str = "kpc",
        velocity: str = "km s^-1",
        mass: str = "Msol",
        persistent: bool = True,
        convert_parent: bool = True,
    ) -> Any: ...

class HaloCatalogue(
    snapshot.util.ContainerWithPhysicalUnitsOption, iter_subclasses.IterableSubclasses
):
    number_mapper: HaloNumberMapper

    def __init__(self, sim: Any, number_mapper: Any) -> None: ...
    def load_all(self) -> Any: ...
    def precalculate(self) -> Any: ...
    def get_properties_one_halo(self, halo_number: Any) -> dict: ...
    def get_properties_all_halos(self, with_units: bool = True) -> dict: ...
    def get_dummy_halo(self, halo_number: Any) -> DummyHalo: ...
    def __len__(self) -> int: ...
    def __iter__(self) -> Iterable[Halo]: ...
    def keys(self) -> Any: ...
    def __getitem__(self, item: Any) -> Halo | SubhaloCatalogue: ...
    @property
    def base(self) -> snapshot.SimSnap: ...
    def contains(self, halo_number: int) -> bool: ...
    def __contains__(self, halo_number: Any) -> bool: ...
    def get_group_array(
        self, family: Any | None = None, use_index: bool = False, fill_value: int = -1
    ) -> Any: ...
    def load_copy(self, halo_number: Any) -> Any: ...
    def physical_units(
        self,
        distance: str = "kpc",
        velocity: str = "km s^-1",
        mass: str = "Msol",
        persistent: bool = True,
        convert_parent: bool = False,
    ) -> Any: ...
