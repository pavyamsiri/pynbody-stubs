from typing import Any

# NOTE: Matplotlib's dynamically configured artist and keyword APIs are not precisely typed.
from .. import transformation as transformation
from ..analysis import angmom as angmom
from ..analysis import halo as halo
from ..analysis import profile as profile

logger: Any

def rotation_curve(
    sim: Any,
    center: bool = True,
    r_units: str = "kpc",
    v_units: str = "km s^-1",
    nbins: int = 50,
    bin_spacing: str = "log",
    quick: bool = False,
    rmin: Any | None = None,
    rmax: Any | None = None,
    parts: bool = False,
    **kwargs: Any,
) -> Any: ...
def density_profile(
    sim: Any,
    center: bool = True,
    r_units: Any | None = None,
    rho_units: Any | None = None,
    rmin: Any | None = None,
    rmax: Any | None = None,
    nbins: int = 50,
    bin_spacing: str = "log",
    **kwargs: Any,
) -> Any: ...
