from optype import numpy as onp

from ..family import Family
from ..snapshot import SimSnap
from . import HaloCatalogue

class SubhaloCatalogue(HaloCatalogue):
    def __init__(
        self,
        full_halo_catalogue: HaloCatalogue,
        subhalo_numbers: onp.AnyIntegerArray,
    ) -> None: ...
    def load_all(self) -> None: ...
    def get_group_array(
        self,
        family: Family | str | None = None,
        use_index: bool = False,
        fill_value: int = -1,
    ) -> onp.AnyIntegerArray: ...
    def physical_units(
        self,
        distance: str = "kpc",
        velocity: str = "km s^-1",
        mass: str = "Msol",
        persistent: bool = True,
        convert_parent: bool = False,
    ) -> None: ...
    def load_copy(self, halo_number: int) -> SimSnap: ...
