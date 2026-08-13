from typing import Any

from . import HaloCatalogue as HaloCatalogue
from .details.number_mapping import (
    create_halo_number_mapper as create_halo_number_mapper,
)
from .details.particle_indices import HaloParticleIndices as HaloParticleIndices

class HaloNumberCatalogue(HaloCatalogue):
    def __init__(
        self, sim: Any, array: str = "grp", ignore: Any | None = None, **kwargs: Any
    ) -> None: ...
    def get_group_array(
        self, family: Any | None = None, use_index: bool = False, fill_value: int = -1
    ) -> Any: ...

class AmigaGrpCatalogue(HaloNumberCatalogue):
    def __init__(self, sim: Any) -> None: ...
