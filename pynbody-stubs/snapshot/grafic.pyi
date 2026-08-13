from typing import Any

from .. import analysis as analysis
from .. import chunk as chunk
from .. import family as family
from .. import units as units
from ..extern.cython_fortran_utils import FortranFile as FortranFile
from ..util import grid_gen as grid_gen
from . import SimSnap as SimSnap

Tcmb: float

class GrafICSnap(SimSnap):
    def __init__(
        self, f: Any, take: Any | None = None, use_pos_file: bool = True
    ) -> None: ...
