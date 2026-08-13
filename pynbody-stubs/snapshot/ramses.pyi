from collections.abc import Callable, Iterable
from logging import Logger
from multiprocessing.pool import Pool
from os import PathLike

import numpy as np

from ..array import SimArray
from ..family import Family
from .simsnap import SimSnap

type _HeaderField = tuple[str, int, str]
type _Header = tuple[_HeaderField, ...]

logger: Logger
multiprocess_num: int
multiprocess: bool

def remote_exec[**P, R](fn: Callable[P, R]) -> Callable[P, R]: ...
def remote_map[R](
    pool: Pool | None, fn: Callable[[object], R], *iterables: Iterable[object]
) -> list[R]: ...

ramses_particle_header: _Header
ramses_amr_header: _Header
ramses_hydro_header: _Header
ramses_grav_header: _Header
ramses_rt_header: _Header
TYPE_MAP: dict[str, str]
particle_blocks: list[str]
particle_format: list[str]
hydro_blocks: list[str]
grav_blocks: list[str]
rt_blocks: list[str]
particle_distinguisher: list[str]
positive_typemap: list[Family]
negative_typemap: list[Family]

class RamsesSnap(SimSnap):
    reader_pool: Pool | None
    ncpu: int

    def __init__(
        self,
        dirname: str | PathLike[str],
        cpus: list[int] | None = None,
        maxlevel: int | None = None,
        with_gas: bool = True,
        force_gas: bool = False,
        times_are_proper: bool | None = None,
        negative_iords_on_purpose: bool = False,
    ) -> None: ...
    def loadable_keys(self, fam: Family | None = None) -> list[str]: ...
    @property
    def is_cosmological(self) -> bool: ...
    @property
    def is_not_cosmological(self) -> bool: ...
    @property
    def has_negative_iords(self) -> bool: ...
    @property
    def has_potential_negative_iords_bug(self) -> bool: ...
    @property
    def times_are_proper(self) -> bool: ...
    @times_are_proper.setter
    def times_are_proper(self, value: bool) -> None: ...

def mass(sim: SimSnap) -> SimArray[np.floating]: ...
def temp(sim: SimSnap) -> SimArray[np.floating]: ...
