from os import PathLike

from optype import numpy as onp

from ..array import SimArray
from ..snapshot import SimSnap
from . import HaloCatalogue

class AHFCatalogue(HaloCatalogue):
    def __init__(
        self,
        sim: SimSnap,
        filename: str | PathLike[str] | None = None,
        make_grp: bool | None = None,
        get_all_parts: bool | None = None,
        use_iord: bool | None = None,
        ahf_basename: str | PathLike[str] | None = None,
        dosort: bool | None = None,
        only_stat: bool | None = None,
        write_fpos: bool = True,
        halo_numbers: str = "ahf",
        ignore_missing_substructure: bool = True,
        **kwargs: object,
    ) -> None: ...
    @property
    def base(self) -> SimSnap: ...
    def get_properties_one_halo(self, halo_number: int) -> dict[str, object]: ...
    def get_properties_all_halos(
        self, with_units: bool = True
    ) -> dict[str, onp.ArrayND | SimArray]: ...
