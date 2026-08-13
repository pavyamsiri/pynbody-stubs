from collections.abc import Callable, Iterable, Iterator
from typing import Any

import numpy as np

from .. import family as family
from .. import util as util

class LoadControl:
    mem_num_particles: Any
    disk_num_particles: Any

    def __init__(
        self,
        family_slice: dict[family.Family, slice],
        max_chunk: int,
        clauses: np.ndarray | None,
    ) -> None: ...
    def generate_family_id_lists(self) -> Any: ...
    def iterate_with_interrupts(
        self,
        families_on_disk: list[family.Family],
        families_in_memory: list[family.Family],
        disk_interrupt_points: Iterable[int],
        disk_interrupt_fn: Callable[..., object],
        multiskip: bool = False,
    ) -> Any: ...
    def iterate(
        self,
        families_on_disk: list[family.Family],
        families_in_memory: list[family.Family],
        multiskip: bool = False,
    ) -> Iterator[tuple[int, slice | None, slice | None]]: ...
