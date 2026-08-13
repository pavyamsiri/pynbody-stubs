from collections.abc import Callable, Iterable, Iterator

from optype import numpy as onp

from ..family import Family

type _Instruction = tuple[int, slice | onp.AnyIntegerArray | None, slice | None]

class LoadControl:
    mem_num_particles: int
    disk_num_particles: int
    mem_family_slice: dict[Family, slice]
    def __init__(
        self,
        family_slice: dict[Family, slice],
        max_chunk: int,
        clauses: onp.AnyIntegerArray | None,
    ) -> None: ...
    def generate_family_id_lists(self) -> None: ...
    def iterate_with_interrupts(
        self,
        families_on_disk: list[Family],
        families_in_memory: list[Family],
        disk_interrupt_points: Iterable[int],
        disk_interrupt_fn: Callable[[int], object],
        multiskip: bool = False,
    ) -> Iterator[_Instruction]: ...
    def iterate(
        self,
        families_on_disk: list[Family],
        families_in_memory: list[Family],
        multiskip: bool = False,
    ) -> Iterator[_Instruction]: ...
