from collections.abc import Callable, Mapping

import numpy as np
from numpy.typing import ArrayLike
from optype import numpy as onp

from ..array import SimArray
from ..snapshot.simsnap import SimSnap
from ..transformation import Transformation

type _Matrix = onp.Array2D[np.floating]

def ang_mom_vec(snap: SimSnap) -> SimArray[np.float32] | SimArray[np.float64]: ...
def ang_mom_vec_units(snap: SimSnap) -> SimArray[np.float32] | SimArray[np.float64]: ...
def spin_parameter(snap: SimSnap) -> float: ...
def calc_sideon_matrix(
    angmom_vec: ArrayLike, along: ArrayLike = [1.0, 0.0, 0.0]
) -> _Matrix: ...
def calc_faceon_matrix(
    angmom_vec: ArrayLike, up: ArrayLike = [0.0, 1.0, 0.0]
) -> _Matrix: ...
def align(
    h: SimSnap,
    vec_to_xform: Callable[[ArrayLike], _Matrix],
    disk_size: str = "5 kpc",
    move_all: bool = True,
    already_centered: bool = False,
    center_kwargs: Mapping[str, object] | None = None,
) -> Transformation: ...
def sideon(h: SimSnap, **kwargs: object) -> Transformation: ...
def faceon(h: SimSnap, **kwargs: object) -> Transformation: ...
