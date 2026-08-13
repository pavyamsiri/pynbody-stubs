from typing import Any

from pynbody.snapshot.ramses import RamsesSnap as RamsesSnap

from .. import config_parser as config_parser
from ..analysis.cosmology import age as age
from ..analysis.cosmology import tau as tau
from ..units import Unit as Unit

ramses_utils: Any
part2birth_path: Any

def convert_to_tipsy_simple(
    output: Any, halo: int = 0, filt: Any | None = None
) -> Any: ...
def get_tipsy_units(sim: Any) -> Any: ...
def convert_to_tipsy_fullbox(s: Any, write_param: bool = True) -> Any: ...
def write_tipsy_param(sim: Any, tipsyfile: Any) -> Any: ...
def write_ahf_input(sim: Any, tipsyfile: Any) -> Any: ...
def get_tform(
    sim: Any,
    *,
    times_are_proper: bool | None,
    use_part2birth: bool | None = None,
    part2birth_path: str = ...,
) -> Any: ...
