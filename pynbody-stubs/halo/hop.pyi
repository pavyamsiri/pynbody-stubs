from typing import Any

from .number_array import HaloNumberCatalogue as HaloNumberCatalogue

class HOPCatalogue(HaloNumberCatalogue):
    dtype: Any

    def __init__(self, sim: Any, filename: Any | None = None) -> None: ...
