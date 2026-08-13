from os import PathLike

import numpy as np
from optype import numpy as onp

from ..array import SimArray
from ..snapshot import SimSnap
from . import HaloCatalogue

type _Revision = int | str

class RockstarFormatRevisionError(RuntimeError): ...

class RockstarCatalogue(HaloCatalogue):
    def __init__(
        self,
        sim: SimSnap,
        filename: str | PathLike[str] | None = None,
        format_revision: _Revision | None = None,
    ) -> None: ...
    def get_properties_one_halo(self, halo_number: int) -> dict[str, object]: ...
    def get_properties_all_halos(
        self, with_units: bool = True
    ) -> dict[str, onp.ArrayND | SimArray]: ...

class _RockstarCatalogueOneCpu:
    head_type: np.dtype[np.void]
    halo_types: dict[int | str, np.dtype[np.void]]

    def __init__(
        self,
        filename: str | PathLike[str] | None = None,
        format_revision: _Revision | None = None,
    ) -> None: ...
    def __len__(self) -> int: ...
    def read_properties_for_halo(self, n: int) -> dict[str, object]: ...
    def read_properties_all_halos(self) -> dict[str, onp.ArrayND]: ...
    def get_halo_numbers(self) -> onp.AnyIntegerArray: ...
    def read_iords_for_halo(self, num: int) -> onp.AnyIntegerArray: ...
    def read_iords_for_all_halos(
        self,
    ) -> tuple[onp.AnyIntegerArray, onp.Array2D[np.integer]]: ...
