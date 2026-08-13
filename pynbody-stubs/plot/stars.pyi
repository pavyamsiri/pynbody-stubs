from typing import Any

# NOTE: Matplotlib's dynamically configured artist and keyword APIs are not precisely typed.
from .. import array as array
from .. import filt as filt
from .. import transformation as transformation
from .. import units as units
from ..analysis import angmom as angmom
from ..analysis import cosmology as cosmology
from ..analysis import profile as profile
from ..sph import kernels as kernels
from ..sph import render_spherical_image as render_spherical_image
from ..sph import renderers as renderers

logger: Any

def contour_surface_brightness(
    sim: Any,
    band: str = "v",
    width: int = 50,
    resolution: Any | None = None,
    axes: Any | None = None,
    label: bool = True,
    contour_kwargs: Any | None = None,
    smooth_floor: float = 0.0,
) -> Any: ...
def render(
    sim: Any,
    r_band: str = "I",
    g_band: str = "V",
    b_band: str = "U",
    width: int = 50,
    r_scale: float = 0.5,
    g_scale: float = 1.0,
    b_scale: float = 1.0,
    with_dust: bool = False,
    dynamic_range: float = 2.0,
    mag_range: Any | None = None,
    resolution: Any | None = None,
    noplot: bool = False,
    return_image: bool = False,
    return_range: bool = False,
) -> Any: ...
def render_mollweide(
    sim: Any,
    r_band: str = "I",
    g_band: str = "V",
    b_band: str = "U",
    r_scale: float = 0.5,
    g_scale: float = 1.0,
    b_scale: float = 1.0,
    mag_range: Any | None = None,
    dynamic_range: float = 2.0,
    nside: Any | None = None,
    with_dust: bool = False,
    noplot: bool = False,
    return_image: bool = False,
    return_range: bool = False,
    xsize: int = 1600,
) -> Any: ...
def sfh(
    sim: Any,
    massform: bool = True,
    trange: Any | None = None,
    bins: int = 100,
    **kwargs: Any,
) -> Any: ...
def schmidtlaw(
    sim: Any,
    center: bool = True,
    pretime: str = "50 Myr",
    diskheight: str = "3 kpc",
    rmax: str = "20 kpc",
    compare: bool = False,
    bins: int = 10,
    **kwargs: Any,
) -> Any: ...
def sbprofile(
    sim: Any,
    band: str = "V",
    diskheight: str = "3 kpc",
    rmax: str = "20 kpc",
    binning: str = "equaln",
    center: bool = True,
    fit_exp: Any | None = None,
    fit_sersic: Any | None = None,
    **kwargs: Any,
) -> Any: ...
