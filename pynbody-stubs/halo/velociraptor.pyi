from typing import Any

from .. import array as array
from .. import units as units
from .. import util as util
from . import HaloCatalogue as HaloCatalogue
from . import HaloParticleIndices as HaloParticleIndices
from .details import number_mapping as number_mapping

class VelociraptorCatalogue(HaloCatalogue):
    def __init__(
        self, sim: Any, filename: Any | None = None, include_unbound: bool = False
    ) -> None: ...
    def get_properties_one_halo(self, halo_number: Any) -> dict: ...
    def get_properties_all_halos(self, with_units: bool = True) -> dict: ...
