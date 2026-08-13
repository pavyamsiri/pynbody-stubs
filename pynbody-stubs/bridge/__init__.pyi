import abc
from typing import Any

import numpy as np

from .. import snapshot

class AbstractBridge(abc.ABC):
    def __init__(self, start: snapshot.SimSnap, end: snapshot.SimSnap) -> None: ...
    @abc.abstractmethod
    def __call__(self, s: snapshot.SubSnap) -> snapshot.SubSnap: ...
    def match_halos(
        self,
        halos_1: Any,
        halos_2: Any,
        /,
        threshold: float = 0.5,
        use_family: Any | None = None,
        fill_value: int = -1,
        use_halo_indexes: bool = False,
    ) -> Any: ...
    def fuzzy_match_halos(
        self,
        halos_1: Any,
        halos_2: Any,
        /,
        threshold: float = 0.01,
        use_family: Any | None = None,
        use_halo_indexes: bool = False,
    ) -> dict[int, list[tuple[int, float]]]: ...
    def count_particles_in_common(
        self,
        halos_1: Any,
        halos_2: Any,
        /,
        max_num_halos: Any | None = None,
        use_family: Any | None = None,
    ) -> np.ndarray: ...
    def match_catalog(
        self,
        min_index: int = 1,
        max_index: int = 30,
        threshold: float = 0.5,
        groups_1: Any | None = None,
        groups_2: Any | None = None,
        use_family: Any | None = None,
    ) -> Any: ...
    def fuzzy_match_catalog(
        self,
        min_index: int = 1,
        max_index: int = 30,
        threshold: float = 0.01,
        groups_1: Any | None = None,
        groups_2: Any | None = None,
        use_family: Any | None = None,
        only_family: Any | None = None,
    ) -> Any: ...
    def catalog_transfer_matrix(
        self,
        min_index: int = 1,
        max_index: int = 30,
        groups_1: Any | None = None,
        groups_2: Any | None = None,
        use_family: Any | None = None,
        only_family: Any | None = None,
    ) -> Any: ...

class OneToOneBridge(AbstractBridge):
    def __init__(self, start: snapshot.SimSnap, end: snapshot.SimSnap) -> None: ...
    def __call__(self, s: Any) -> Any: ...

class OrderBridge(AbstractBridge):
    monotonic: Any
    allow_family_change: Any

    def __init__(
        self,
        start: Any,
        end: Any,
        order_array: str = "iord",
        monotonic: bool = True,
        allow_family_change: bool = False,
        only_families: Any | None = None,
    ) -> None: ...
    def __call__(self, s: Any) -> Any: ...

class RamsesBugOrderBridge(OrderBridge):
    def __init__(
        self,
        start: Any,
        end: Any,
        order_array: str = "iord",
        monotonic: bool = False,
        allow_family_change: bool = False,
        only_families: Any | None = None,
    ) -> None: ...

def bridge_factory(a: snapshot.SimSnap, b: snapshot.SimSnap) -> AbstractBridge: ...
