from collections.abc import Sequence
from os import PathLike

from ..snapshot import SimSnap
from ..units import UnitBase
from . import HaloCatalogue

type _HeaderField = tuple[str, int, str]
type _Headers = Sequence[_HeaderField]

unit_length: UnitBase
unit_vel: UnitBase
unit_mass: UnitBase
unit_angular_momentum: UnitBase
unit_energy: UnitBase
unit_temperature: UnitBase
unit_density: UnitBase
UNITS: dict[str, UnitBase]

class BaseAdaptaHOPCatalogue(HaloCatalogue):
    def __init__(
        self,
        sim: SimSnap,
        filename: str | PathLike[str] | None = None,
        read_contamination: bool | None = None,
        longint: bool | None = None,
    ) -> None: ...
    @staticmethod
    def convert_i8b(
        original_headers: _Headers, longint: bool
    ) -> tuple[_HeaderField, ...]: ...
    def get_properties_one_halo(self, halo_number: int) -> dict[str, object]: ...

class NewAdaptaHOPCatalogue(BaseAdaptaHOPCatalogue): ...
class NewAdaptaHOPCatalogueFullyLongInts(NewAdaptaHOPCatalogue): ...
class AdaptaHOPCatalogue(BaseAdaptaHOPCatalogue): ...
