from os import PathLike

from optype import numpy as onp

from .simsnap import SimSnap

Tcmb: float

class GrafICSnap(SimSnap):
    def __init__(
        self,
        f: str | PathLike[str],
        take: onp.AnyIntegerArray | None = None,
        use_pos_file: bool = True,
    ) -> None: ...
