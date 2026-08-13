import numpy as np
from optype import numpy as onp

from ..array import SimArray
from ..snapshot.simsnap import SimSnap

type _FloatArray = onp.ArrayND[np.floating]
type _Positions = onp.Array2D[np.floating]
type _Softening = float | SimArray | None

def direct[SCT: np.floating](
    f: SimSnap,
    ipos: onp.Array2D[SCT],
    eps: _Softening = None,
    num_threads: int | None = None,
) -> tuple[SimArray[SCT], SimArray[SCT]]: ...
def all_direct(f: SimSnap, eps: _Softening = None) -> None: ...
def all_pm(f: SimSnap, ngrid: int = 10) -> None: ...
def pm[SCT: np.floating](
    f: SimSnap,
    ipos: onp.Array2D[SCT],
    ngrid: int = 10,
    x0: float | None = None,
    x1: float | None = None,
) -> tuple[SimArray[SCT], SimArray[SCT]]: ...
def midplane_rot_curve[SCT: np.floating](
    f: SimSnap, rxy_points: onp.ArrayND[SCT], eps: _Softening = None
) -> SimArray[SCT]: ...
def midplane_potential[SCT: np.floating](
    f: SimSnap, rxy_points: onp.ArrayND[SCT], eps: _Softening = None
) -> SimArray[SCT]: ...
