import logging
from collections.abc import Callable, Sequence
from typing import Literal, overload

import numpy as np
from numpy.typing import ArrayLike
from optype import numpy as onp

from ..array import SimArray
from ..family import Family
from ..snapshot.simsnap import SimSnap
from ..transformation import Transformation
from ..units import UnitBase

type _FloatSimArray = SimArray[np.float32] | SimArray[np.float64]
type _Length = float | np.floating | str | UnitBase
type _CenterResult = _FloatSimArray | tuple[_FloatSimArray, _FloatSimArray]
type _CenterFunction = Callable[[SimSnap], _CenterResult]

logger: logging.Logger

@overload
def shrink_sphere_center(
    sim: SimSnap,
    r: _Length | None = None,
    shrink_factor: float = 0.7,
    min_particles: int = 100,
    num_threads: int | None = None,
    particles_for_velocity: Literal[0] = 0,
    families_for_velocity: Sequence[Family | str] = ["dm", "star"],
) -> _FloatSimArray: ...
@overload
def shrink_sphere_center(
    sim: SimSnap,
    r: _Length | None = None,
    shrink_factor: float = 0.7,
    min_particles: int = 100,
    num_threads: int | None = None,
    particles_for_velocity: int = ...,
    families_for_velocity: Sequence[Family | str] = ["dm", "star"],
) -> _CenterResult: ...
def virial_radius(
    sim: SimSnap,
    cen: ArrayLike | None = None,
    overden: float = 178,
    r_max: _Length | None = None,
    rho_def: Literal["matter", "critical"] = "matter",
) -> float | np.floating: ...
def hybrid_center(
    sim: SimSnap, r: _Length = "3 kpc", **kwargs: object
) -> _CenterResult: ...
def vel_center(
    sim: SimSnap,
    cen_size: _Length = "1 kpc",
    return_cen: bool = False,
    move_all: bool = True,
    **kwargs: object,
) -> _FloatSimArray | Transformation: ...
def center(
    sim: SimSnap,
    mode: str | _CenterFunction | None = None,
    return_cen: bool = False,
    with_velocity: bool = True,
    cen_size: _Length = "1 kpc",
    cen_num_particles: int = 10000,
    move_all: bool = True,
    wrap: bool = False,
    **kwargs: object,
) -> _FloatSimArray | Transformation: ...
def halo_shape(
    sim: SimSnap,
    N: int = 100,
    rin: _Length | None = None,
    rout: _Length | None = None,
    bins: Literal["equal", "log", "lin"] = "equal",
) -> tuple[
    _FloatSimArray,
    onp.Array1D[np.float64],
    onp.Array1D[np.float64],
    onp.Array1D[np.float64],
    onp.Array3D[np.float64],
]: ...
def shape(
    sim: SimSnap,
    nbins: int = 100,
    rmin: _Length | None = None,
    rmax: _Length | None = None,
    bins: Literal["equal", "log", "lin"] = "equal",
    ndim: Literal[2, 3] = 3,
    max_iterations: int = 10,
    tol: float = 0.001,
    justify: bool = False,
) -> tuple[
    _FloatSimArray,
    _FloatSimArray,
    onp.Array1D[np.int64],
    onp.Array3D[np.float64],
]: ...
