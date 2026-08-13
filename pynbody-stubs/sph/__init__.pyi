from time import process_time as process_time
from typing import Any

from .. import config_parser as config_parser
from .. import kdtree as kdtree
from .. import units as units
from . import kernels as kernels
from . import renderers as renderers

logger: Any

def smooth(sim: Any) -> Any: ...
def rho(sim: Any) -> Any: ...
def render_spherical_image(
    snap: Any,
    quantity: str = "rho",
    nside: Any | None = None,
    kernel: Any | None = None,
    denoise: Any | None = None,
    out_units: Any | None = None,
    threaded: Any | None = None,
    weight: Any | None = None,
    distance: Any | None = None,
    qty: Any | None = None,
) -> Any: ...
def render_3d_grid(
    snap: Any,
    quantity: str = "rho",
    nx: Any | None = None,
    ny: Any | None = None,
    nz: Any | None = None,
    width: str = "10 kpc",
    x2: Any | None = None,
    out_units: Any | None = None,
    kernel: Any | None = None,
    approximate_fast: Any | None = None,
    threaded: Any | None = None,
    denoise: Any | None = None,
    qty: Any | None = None,
) -> Any: ...
def to_3d_grid(*args: Any, **kwargs: Any) -> Any: ...
def render_image(*args: Any, **kwargs: Any) -> Any: ...
