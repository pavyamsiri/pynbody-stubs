from os import PathLike

import numpy as np
from pynbody.snapshot.ramses import RamsesSnap as RamsesSnap

from ..array import SimArray
from ..filt import Filter
from ..snapshot.simsnap import SimSnap
from ..units import Unit as Unit
from ..units import UnitBase

type _Path = str | PathLike[str]
type _TipsyUnits = tuple[UnitBase, UnitBase, UnitBase, UnitBase, UnitBase]

ramses_utils: str
part2birth_path: str

def convert_to_tipsy_simple(
    output: SimSnap, halo: int = 0, filt: Filter | None = None
) -> None: ...
def get_tipsy_units(sim: RamsesSnap) -> _TipsyUnits: ...
def convert_to_tipsy_fullbox(s: RamsesSnap | str, write_param: bool = True) -> None: ...
def write_tipsy_param(sim: RamsesSnap, tipsyfile: _Path) -> None: ...
def write_ahf_input(sim: RamsesSnap, tipsyfile: _Path) -> None: ...
def get_tform(
    sim: SimSnap,
    *,
    times_are_proper: bool,
    use_part2birth: bool | None = None,
    part2birth_path: str = ...,
) -> SimArray[np.float64]: ...
