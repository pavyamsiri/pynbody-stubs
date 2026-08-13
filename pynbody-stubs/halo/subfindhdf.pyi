from typing import Any

from .. import array as array
from .. import config_parser as config_parser
from .. import snapshot as snapshot
from .. import units as units
from ..snapshot import gadgethdf as gadgethdf
from . import Halo as Halo
from . import HaloCatalogue as HaloCatalogue
from .details import number_mapping as number_mapping
from .details import particle_indices as particle_indices
from .subhalo_catalogue import SubhaloCatalogue as SubhaloCatalogue

class SubFindHDFHaloCatalogue(HaloCatalogue):
    def __init__(
        self,
        sim: Any,
        filename: Any | None = None,
        subs: Any | None = None,
        subhalos: bool = False,
        _inherit_data_from: Any | None = None,
    ) -> None: ...
    def get_properties_one_halo(self, halo_number: Any) -> Any: ...
    def get_properties_all_halos(self, with_units: bool = True) -> dict: ...

class Gadget4SubfindHDFCatalogue(SubFindHDFHaloCatalogue):
    def __init__(
        self, sim: Any, filename: Any | None = None, **kwargs: Any
    ) -> None: ...

class ArepoSubfindHDFCatalogue(Gadget4SubfindHDFCatalogue): ...
class TNGSubfindHDFCatalogue(ArepoSubfindHDFCatalogue): ...
