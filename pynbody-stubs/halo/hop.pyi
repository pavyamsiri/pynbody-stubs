from os import PathLike

import numpy as np

from ..snapshot import SimSnap
from .number_array import HaloNumberCatalogue

class HOPCatalogue(HaloNumberCatalogue):
    dtype: type[np.int32]

    def __init__(
        self, sim: SimSnap, filename: str | PathLike[str] | None = None
    ) -> None: ...
