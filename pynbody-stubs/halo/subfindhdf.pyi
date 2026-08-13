from os import PathLike

from optype import numpy as onp

from ..array import SimArray
from ..snapshot import SimSnap
from . import HaloCatalogue

class SubFindHDFHaloCatalogue(HaloCatalogue):
    def __init__(
        self,
        sim: SimSnap,
        filename: str | PathLike[str] | None = None,
        subs: bool | None = None,
        subhalos: bool = False,
        _inherit_data_from: SubFindHDFHaloCatalogue | None = None,
    ) -> None: ...
    def get_properties_one_halo(self, halo_number: int) -> dict[str, object]: ...
    def get_properties_all_halos(
        self, with_units: bool = True
    ) -> dict[str, onp.ArrayND | SimArray]: ...

class Gadget4SubfindHDFCatalogue(SubFindHDFHaloCatalogue):
    def __init__(
        self,
        sim: SimSnap,
        filename: str | PathLike[str] | None = None,
        **kwargs: object,
    ) -> None: ...

class ArepoSubfindHDFCatalogue(Gadget4SubfindHDFCatalogue): ...
class TNGSubfindHDFCatalogue(ArepoSubfindHDFCatalogue): ...
