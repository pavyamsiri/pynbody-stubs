import abc
from collections.abc import Sequence
from typing import Literal, overload

import numpy as np
from optype import numpy as onp

from ..family import Family
from ..halo import HaloCatalogue
from ..snapshot import SimSnap

type _FamilyLike = Family | str
type _Matches = dict[int, int]
type _FuzzyMatches = dict[int, list[tuple[int, float | np.floating]]]

class AbstractBridge(abc.ABC):
    def __init__(self, start: SimSnap, end: SimSnap) -> None: ...
    @abc.abstractmethod
    def __call__(self, s: SimSnap) -> SimSnap: ...
    @overload
    def match_halos(
        self,
        halos_1: HaloCatalogue,
        halos_2: HaloCatalogue,
        /,
        threshold: float = 0.5,
        use_family: _FamilyLike | None = None,
        fill_value: int = -1,
        use_halo_indexes: Literal[False] = False,
    ) -> _Matches: ...
    @overload
    def match_halos(
        self,
        halos_1: HaloCatalogue,
        halos_2: HaloCatalogue,
        /,
        threshold: float,
        use_family: _FamilyLike | None,
        fill_value: int,
        use_halo_indexes: Literal[True],
    ) -> onp.Array1D[np.integer]: ...
    def fuzzy_match_halos(
        self,
        halos_1: HaloCatalogue,
        halos_2: HaloCatalogue,
        /,
        threshold: float = 0.01,
        use_family: _FamilyLike | None = None,
        use_halo_indexes: bool = False,
    ) -> _FuzzyMatches: ...
    def count_particles_in_common(
        self,
        halos_1: HaloCatalogue,
        halos_2: HaloCatalogue,
        /,
        max_num_halos: int | None = None,
        use_family: _FamilyLike | None = None,
    ) -> onp.Array2D[np.integer]: ...
    def match_catalog(
        self,
        min_index: int = 1,
        max_index: int = 30,
        threshold: float = 0.5,
        groups_1: HaloCatalogue | None = None,
        groups_2: HaloCatalogue | None = None,
        use_family: _FamilyLike | None = None,
    ) -> onp.Array1D[np.integer]: ...
    def fuzzy_match_catalog(
        self,
        min_index: int = 1,
        max_index: int = 30,
        threshold: float = 0.01,
        groups_1: HaloCatalogue | None = None,
        groups_2: HaloCatalogue | None = None,
        use_family: _FamilyLike | None = None,
        only_family: _FamilyLike | None = None,
    ) -> list[list[tuple[int, float | np.floating]]]: ...
    def catalog_transfer_matrix(
        self,
        min_index: int = 1,
        max_index: int = 30,
        groups_1: HaloCatalogue | None = None,
        groups_2: HaloCatalogue | None = None,
        use_family: _FamilyLike | None = None,
        only_family: _FamilyLike | None = None,
    ) -> onp.Array2D[np.integer]: ...

class OneToOneBridge(AbstractBridge):
    def __init__(self, start: SimSnap, end: SimSnap) -> None: ...
    def __call__(self, s: SimSnap) -> SimSnap: ...

class OrderBridge(AbstractBridge):
    monotonic: bool
    allow_family_change: bool

    def __init__(
        self,
        start: SimSnap,
        end: SimSnap,
        order_array: str = "iord",
        monotonic: bool = True,
        allow_family_change: bool = False,
        only_families: Sequence[_FamilyLike] | None = None,
    ) -> None: ...
    def __call__(self, s: SimSnap) -> SimSnap: ...

class RamsesBugOrderBridge(OrderBridge):
    def __init__(
        self,
        start: SimSnap,
        end: SimSnap,
        order_array: str = "iord",
        monotonic: bool = False,
        allow_family_change: bool = False,
        only_families: Sequence[_FamilyLike] | None = None,
    ) -> None: ...

def bridge_factory(a: SimSnap, b: SimSnap) -> AbstractBridge: ...
