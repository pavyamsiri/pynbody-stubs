import numpy as np

from ..array import SimArray
from ..family import Family
from ..snapshot import SimSnap
from . import HaloCatalogue

class HaloNumberCatalogue(HaloCatalogue):
    def __init__(
        self,
        sim: SimSnap,
        array: str = "grp",
        ignore: int | np.integer | None = None,
        **kwargs: object,
    ) -> None: ...
    def get_group_array(
        self,
        family: Family | str | None = None,
        use_index: bool = False,
        fill_value: int = -1,
    ) -> SimArray[np.integer]: ...

class AmigaGrpCatalogue(HaloNumberCatalogue):
    def __init__(self, sim: SimSnap) -> None: ...
