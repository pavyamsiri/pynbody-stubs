from logging import Logger

import numpy as np
from optype import numpy as onp

from ..array import SimArray
from ..snapshot import SimSnap
from ..units import UnitBase
from . import kernels as kernels
from . import renderers as renderers

type _Quantity = str | onp.Array1D[np.floating]
type _Kernel = str | type[kernels.KernelBase] | kernels.KernelBase
type _Length = float | str | UnitBase
type _Weight = bool | str | onp.Array1D[np.floating]

logger: Logger

def smooth[T: np.floating](sim: SimSnap) -> SimArray[T]: ...
def rho[T: np.floating](sim: SimSnap) -> SimArray[T]: ...
def render_spherical_image(
    snap: SimSnap,
    quantity: _Quantity = "rho",
    nside: int | None = None,
    kernel: _Kernel | None = None,
    denoise: bool | None = None,
    out_units: str | UnitBase | None = None,
    threaded: bool | None = None,
    weight: _Weight | None = None,
    distance: _Length | None = None,
    qty: _Quantity | None = None,
) -> SimArray[np.floating]: ...
def render_3d_grid(
    snap: SimSnap,
    quantity: _Quantity = "rho",
    nx: int | None = None,
    ny: int | None = None,
    nz: int | None = None,
    width: _Length = "10 kpc",
    x2: float | None = None,
    out_units: str | UnitBase | None = None,
    kernel: _Kernel | None = None,
    approximate_fast: bool | None = None,
    threaded: bool | None = None,
    denoise: bool | None = None,
    qty: _Quantity | None = None,
) -> SimArray[np.floating]: ...
def to_3d_grid(
    snap: SimSnap,
    quantity: _Quantity = "rho",
    nx: int | None = None,
    ny: int | None = None,
    nz: int | None = None,
    width: _Length = "10 kpc",
    x2: float | None = None,
    out_units: str | UnitBase | None = None,
    kernel: _Kernel | None = None,
    approximate_fast: bool | None = None,
    threaded: bool | None = None,
    denoise: bool | None = None,
    qty: _Quantity | None = None,
) -> SimArray[np.floating]: ...
def render_image(
    sim: SimSnap,
    /,
    quantity: _Quantity = "rho",
    width: _Length = 10.0,
    resolution: int | None = None,
    nx: int | None = None,
    ny: int | None = None,
    nz: int | None = None,
    nside: int | None = None,
    shell_distance: _Length | None = None,
    out_units: str | UnitBase | None = None,
    weight: _Weight | None = None,
    restrict_depth: bool = False,
    kernel: _Kernel | None = None,
    smooth_floor: float = 0.0,
    z_camera: float | None = None,
    threaded: bool | None = None,
    approximate_fast: bool | None = None,
    denoise: bool | None = None,
    target: str = "image",
) -> SimArray[np.floating]: ...
