import pathlib
from collections.abc import Generator
from typing import Any

from .. import halo as halo
from .. import units as units
from .. import util as util
from .gadgethdf import GadgetHDFSnap as GadgetHDFSnap
from .gadgethdf import _GadgetHdfMultiFileManager

class SwiftMultiFileManager(_GadgetHdfMultiFileManager):
    def __init__(
        self, filename: pathlib.Path, take_cells: Any, take_region: Any, mode: str = "r"
    ) -> None: ...
    def get_unit_attrs(self) -> Any: ...
    def get_header_attrs(self) -> Any: ...
    def is_virtual(self) -> Any: ...
    def iter_particle_groups_with_name(
        self, hdf_family_name: Any
    ) -> Generator[Any]: ...

class ExtractScalarWrapper:
    underlying: Any

    def __init__(self, underlying: Any) -> None: ...
    def __getitem__(self, name: Any) -> Any: ...

class SwiftSnap(GadgetHDFSnap):
    def __init__(
        self,
        filename: Any,
        take_swift_cells: Any | None = None,
        take_region: Any | None = None,
    ) -> None: ...
    def halos(self, *args: Any, **kwargs: Any) -> Any: ...
