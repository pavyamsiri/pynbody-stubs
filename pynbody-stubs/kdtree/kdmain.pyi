from typing import Protocol

import numpy as np
from optype import numpy as onp

type NeighborList = tuple[int, float, list[int], list[float]]

class TreeHandle(Protocol): ...
class SmoothingContext(Protocol): ...

def init[T: np.floating](
    pos: onp.Array2D[T], mass: onp.Array1D[T], leafsize: int
) -> TreeHandle: ...
def get_node_count(tree: TreeHandle) -> int: ...
def build(
    tree: TreeHandle,
    nodes: onp.Array1D[np.void],
    particle_offsets: onp.AnyIntegerArray,
    num_threads: int,
) -> None: ...
def import_prebuilt(
    tree: TreeHandle,
    nodes: onp.Array1D[np.void],
    particle_offsets: onp.AnyIntegerArray,
    num_threads: int,
) -> None: ...
def domain_decomposition(tree: TreeHandle, num_threads: int) -> None: ...
def free(tree: TreeHandle) -> None: ...
def nn_start(
    tree: TreeHandle, neighbours: int, boxsize: float | None
) -> SmoothingContext: ...
def nn_next(
    tree: TreeHandle, smoothing_context: SmoothingContext
) -> NeighborList | None: ...
def nn_rewind(tree: TreeHandle, smoothing_context: SmoothingContext) -> None: ...
def nn_stop(tree: TreeHandle, smoothing_context: SmoothingContext) -> None: ...
def particles_in_sphere(
    tree: TreeHandle,
    smoothing_context: SmoothingContext,
    x: float,
    y: float,
    z: float,
    radius: float,
) -> onp.AnyIntegerArray: ...
def populate(
    tree: TreeHandle,
    smoothing_context: SmoothingContext,
    property_id: int,
    process_id: int,
    kernel_id: int,
) -> None: ...
def set_arrayref[T: np.generic](
    tree: TreeHandle, array_id: int, array: onp.ArrayND[T]
) -> None: ...
def get_arrayref[T: np.generic](tree: TreeHandle, array_id: int) -> onp.ArrayND[T]: ...
