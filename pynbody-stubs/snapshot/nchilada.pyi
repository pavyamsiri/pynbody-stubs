from typing import Any

from .. import chunk as chunk
from .. import family as family
from .. import units as units
from . import SimSnap as SimSnap
from . import namemapper as namemapper

class NchiladaSnap(SimSnap):
    def __init__(self, filename: Any, **kwargs: Any) -> None: ...
    def loadable_keys(self, fam: Any | None = None) -> Any: ...
