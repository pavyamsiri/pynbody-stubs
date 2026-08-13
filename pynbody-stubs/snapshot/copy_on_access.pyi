from collections.abc import Callable

import numpy as np
from optype import numpy as onp

from ..array import SimArray
from ..family import Family
from .simsnap import SimSnap

type _DerivedArrayFn = Callable[
    [SimSnap], onp.ArrayND[np.generic] | SimArray[np.generic]
]

class UnderlyingClassMixin:
    def __init__(
        self, underlying_class: type[SimSnap], *args: object, **kwargs: object
    ) -> None: ...
    def find_deriving_function(self, name: str) -> _DerivedArrayFn | None: ...

class CopyOnAccessSimSnap(UnderlyingClassMixin, SimSnap):
    properties: dict[str, object]

    def __init__(
        self, base: SimSnap, underlying_class: type[SimSnap] | None = None
    ) -> None: ...
    def loadable_keys(self, fam: Family | None = None) -> list[str]: ...
