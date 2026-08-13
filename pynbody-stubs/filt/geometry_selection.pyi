from collections.abc import Sequence

import numpy as np
from optype import numpy as onp

def selection(
    pos_ar: onp.Array2D[np.floating],
    region: int,
    parameters: Sequence[float],
    wrap: float,
) -> onp.Array1D[np.bool_]: ...
