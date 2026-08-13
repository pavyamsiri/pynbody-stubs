from typing import Any

from .. import array as array
from .. import config as config
from .. import filt as filt
from .. import transformation as transformation
from .. import units as units
from .. import util as util
from . import cosmology as cosmology
from . import profile as profile

logger: Any

def shrink_sphere_center(
    sim: Any,
    r: Any | None = None,
    shrink_factor: float = 0.7,
    min_particles: int = 100,
    num_threads: Any | None = None,
    particles_for_velocity: int = 0,
    families_for_velocity: Any = ["dm", "star"],
) -> Any: ...
def virial_radius(
    sim: Any,
    cen: Any | None = None,
    overden: int = 178,
    r_max: Any | None = None,
    rho_def: str = "matter",
) -> Any: ...
def hybrid_center(sim: Any, r: str = "3 kpc", **kwargs: Any) -> Any: ...
def vel_center(
    sim: Any,
    cen_size: str = "1 kpc",
    return_cen: bool = False,
    move_all: bool = True,
    **kwargs: Any,
) -> Any: ...
def center(
    sim: Any,
    mode: Any | None = None,
    return_cen: bool = False,
    with_velocity: bool = True,
    cen_size: str = "1 kpc",
    cen_num_particles: int = 10000,
    move_all: bool = True,
    wrap: bool = False,
    **kwargs: Any,
) -> Any: ...
def halo_shape(
    sim: Any,
    N: int = 100,
    rin: Any | None = None,
    rout: Any | None = None,
    bins: str = "equal",
) -> Any: ...
def shape(
    sim: Any,
    nbins: int = 100,
    rmin: Any | None = None,
    rmax: Any | None = None,
    bins: str = "equal",
    ndim: int = 3,
    max_iterations: int = 10,
    tol: float = 0.001,
    justify: bool = False,
) -> Any: ...
