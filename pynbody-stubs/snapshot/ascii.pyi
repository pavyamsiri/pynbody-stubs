from os import PathLike

from optype import numpy as onp

from ..family import Family
from .simsnap import SimSnap

class AsciiSnap(SimSnap):
    def __init__(
        self,
        filename: str | PathLike[str],
        take: onp.AnyIntegerArray | None = None,
        header: str | None = None,
    ) -> None: ...
    def loadable_keys(self, fam: Family | None = None) -> list[str]: ...
