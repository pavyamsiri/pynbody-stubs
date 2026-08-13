from os import PathLike

from ..family import Family
from .simsnap import SimSnap

class NchiladaSnap(SimSnap):
    def __init__(self, filename: str | PathLike[str], **kwargs: object) -> None: ...
    def loadable_keys(self, fam: Family | None = None) -> list[str]: ...
