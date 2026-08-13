from typing import Any

from .. import array as array
from .. import config_parser as config_parser
from .. import family as family
from .. import units as units
from ..analysis.cosmology import age as age
from ..extern.cython_fortran_utils import FortranFile as FortranFile
from . import SimSnap as SimSnap
from . import namemapper as namemapper

logger: Any
multiprocess_num: Any
multiprocess: Any
remote_exec: Any
remote_map: Any
ramses_particle_header: Any
ramses_amr_header: Any
ramses_hydro_header: Any
ramses_grav_header: Any
ramses_rt_header: Any
TYPE_MAP: Any
particle_blocks: Any
particle_format: Any
hydro_blocks: Any
grav_blocks: Any
rt_blocks: Any
particle_distinguisher: Any
positive_typemap: Any
negative_typemap: Any

class RamsesSnap(SimSnap):
    reader_pool: Any
    ncpu: Any

    def __init__(
        self,
        dirname: Any,
        cpus: Any | None = None,
        maxlevel: Any | None = None,
        with_gas: bool = True,
        force_gas: bool = False,
        times_are_proper: Any | None = None,
        negative_iords_on_purpose: bool = False,
    ) -> None: ...
    def loadable_keys(self, fam: Any | None = None) -> Any: ...
    @property
    def is_cosmological(self) -> Any: ...
    @property
    def is_not_cosmological(self) -> Any: ...
    @property
    def has_negative_iords(self) -> Any: ...
    @property
    def has_potential_negative_iords_bug(self) -> Any: ...
    @property
    def times_are_proper(self) -> bool: ...
    @times_are_proper.setter
    def times_are_proper(self, value: Any) -> Any: ...

def mass(sim: Any) -> Any: ...
def temp(sim: Any) -> Any: ...
