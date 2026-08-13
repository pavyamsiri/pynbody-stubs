from typing import Any

from .. import snapshot as snapshot
from .. import util as util
from . import HaloCatalogue as HaloCatalogue
from . import HaloParticleIndices as HaloParticleIndices
from . import logger as logger
from .details.number_mapping import (
    NonMonotonicHaloNumberMapper as NonMonotonicHaloNumberMapper,
)
from .details.number_mapping import SimpleHaloNumberMapper as SimpleHaloNumberMapper
from .details.number_mapping import (
    create_halo_number_mapper as create_halo_number_mapper,
)

class AHFCatalogue(HaloCatalogue):
    def __init__(
        self,
        sim: Any,
        filename: Any | None = None,
        make_grp: Any | None = None,
        get_all_parts: Any | None = None,
        use_iord: Any | None = None,
        ahf_basename: Any | None = None,
        dosort: Any | None = None,
        only_stat: Any | None = None,
        write_fpos: bool = True,
        halo_numbers: str = "ahf",
        ignore_missing_substructure: bool = True,
        **kwargs: Any,
    ) -> None: ...
    @property
    def base(self) -> Any: ...
    def get_properties_one_halo(self, halo_number: Any) -> Any: ...
    def get_properties_all_halos(self, with_units: bool = True) -> dict: ...
