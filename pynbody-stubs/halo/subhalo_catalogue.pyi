from typing import Any

from optype import numpy as onp

from . import HaloCatalogue as HaloCatalogue
from .details import number_mapping as number_mapping

class SubhaloCatalogue(HaloCatalogue):
    def __init__(
        self,
        full_halo_catalogue: HaloCatalogue,
        subhalo_numbers: onp.AnyIntegerArray,
    ) -> None: ...
    def load_all(self) -> Any: ...
    def get_group_array(
        self, family: Any | None = None, use_index: bool = False, fill_value: int = -1
    ) -> Any: ...
    def physical_units(
        self,
        distance: str = "kpc",
        velocity: str = "km s^-1",
        mass: str = "Msol",
        persistent: bool = True,
        convert_parent: bool = False,
    ) -> Any: ...
    def load_copy(self, halo_number: Any) -> Any: ...
