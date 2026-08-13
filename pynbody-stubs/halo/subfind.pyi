from typing import Any

from .. import units as units
from ..array import SimArray as SimArray
from . import HaloCatalogue as HaloCatalogue
from .details import number_mapping as number_mapping
from .details import particle_indices as particle_indices
from .subhalo_catalogue import SubhaloCatalogue as SubhaloCatalogue

class SubfindCatalogue(HaloCatalogue):
    dtype_int: Any
    dtype_flt: str
    header: Any

    def __init__(
        self,
        sim: Any,
        filename: Any | None = None,
        subs: Any | None = None,
        subhalos: bool = False,
        ordered: Any | None = None,
        _inherit_data_from: Any | None = None,
    ) -> None: ...
    def get_properties_one_halo(self, halo_number: Any) -> Any: ...
    def get_properties_all_halos(self, with_units: bool = True) -> dict: ...
