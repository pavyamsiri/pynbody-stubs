from typing import Any

from .. import array as array
from .. import units as units
from ..extern.cython_fortran_utils import FortranFile as FortranFile
from . import HaloCatalogue as HaloCatalogue
from . import logger as logger
from .details import iord_mapping as iord_mapping
from .details import number_mapping as number_mapping
from .details.particle_indices import HaloParticleIndices as HaloParticleIndices

unit_length: Any
unit_vel: Any
unit_mass: Any
unit_angular_momentum: Any
unit_energy: Any
unit_temperature: Any
unit_density: Any
UNITS: Any

class BaseAdaptaHOPCatalogue(HaloCatalogue):
    def __init__(
        self,
        sim: Any,
        filename: Any | None = None,
        read_contamination: Any | None = None,
        longint: Any | None = None,
    ) -> None: ...
    @staticmethod
    def convert_i8b(original_headers: Any, longint: Any) -> Any: ...
    def get_properties_one_halo(self, halo_number: Any) -> Any: ...

class NewAdaptaHOPCatalogue(BaseAdaptaHOPCatalogue): ...
class NewAdaptaHOPCatalogueFullyLongInts(NewAdaptaHOPCatalogue): ...
class AdaptaHOPCatalogue(BaseAdaptaHOPCatalogue): ...
