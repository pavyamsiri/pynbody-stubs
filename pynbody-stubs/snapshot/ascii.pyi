from typing import Any

from .. import chunk as chunk
from .. import family as family
from .. import units as units
from . import SimSnap as SimSnap

class AsciiSnap(SimSnap):
    def __init__(
        self, filename: Any, take: Any | None = None, header: Any | None = None
    ) -> None: ...
    def loadable_keys(self, fam: Any | None = None) -> Any: ...
