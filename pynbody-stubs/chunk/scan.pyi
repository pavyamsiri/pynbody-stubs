import numpy as np
from optype import numpy as onp

def scan_for_next_stop(
    ids: onp.Array1D[np.int64], offset_start: int, id_maximum: int
) -> tuple[int, int]: ...
