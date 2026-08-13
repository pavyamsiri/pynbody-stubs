import pathlib
from collections.abc import Generator, Mapping, Sequence

import h5py
import numpy as np
from optype import numpy as onp

from ..filt import Filter
from .gadgethdf import GadgetHDFSnap as GadgetHDFSnap
from .gadgethdf import _GadgetHdfMultiFileManager

type _CellSelection = onp.AnyIntegerArray | Sequence[int]
type _ScalarAttribute = np.generic | int | float | str | bytes

class SwiftMultiFileManager(_GadgetHdfMultiFileManager):
    def __init__(
        self,
        filename: pathlib.Path,
        take_cells: _CellSelection | None,
        take_region: Filter | None,
        mode: str = "r",
    ) -> None: ...
    def get_unit_attrs(self) -> h5py.AttributeManager: ...
    def get_header_attrs(self) -> h5py.AttributeManager: ...
    def is_virtual(self) -> bool: ...
    def iter_particle_groups_with_name(
        self, hdf_family_name: str
    ) -> Generator[h5py.Group]: ...

class ExtractScalarWrapper:
    underlying: Mapping[str, object]

    def __init__(self, underlying: Mapping[str, object]) -> None: ...
    def __getitem__(self, name: str) -> object: ...

class SwiftSnap(GadgetHDFSnap):
    def __init__(
        self,
        filename: str | pathlib.Path,
        take_swift_cells: _CellSelection | None = None,
        take_region: Filter | None = None,
    ) -> None: ...
