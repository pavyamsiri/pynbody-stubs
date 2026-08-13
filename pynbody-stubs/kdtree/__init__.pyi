from collections.abc import Generator
from typing import Any, Self

import numpy as np
from optype import numpy as onp

from ..array import SimArray
from ..sph.kernels import KernelBase
from . import kdmain as kdmain

type NeighborList = tuple[int, float, list[int], list[float]]

class KDTree[SCT: np.floating = np.floating]:
    PROPID_HSM: int
    PROPID_RHO: int
    PROPID_QTYMEAN_1D: int
    PROPID_QTYMEAN_ND: int
    PROPID_QTYDISP_1D: int
    PROPID_QTYDISP_ND: int
    PROPID_QTYDIV: int
    PROPID_QTYCURL: int
    leafsize: int
    kdtree: Any
    kdnodes: onp.Array1D[np.generic]
    particle_offsets: onp.AnyIntegerArray
    boxsize: float
    num_threads: int
    def __init__(
        self,
        pos: onp.Array2D[SCT],
        mass: onp.Array1D[SCT],
        leafsize: int = 32,
        boxsize: float | None = None,
        num_threads: int | None = None,
        shared_mem: bool = False,
    ) -> None: ...
    def serialize(self) -> tuple[onp.Array1D[np.generic], onp.AnyIntegerArray]: ...
    @classmethod
    def deserialize(
        cls,
        pos: onp.Array2D[SCT],
        mass: onp.Array1D[SCT],
        serialized_state: tuple[onp.Array1D[np.generic], onp.AnyIntegerArray],
        num_threads: int | None = None,
        boxsize: float | None = None,
    ) -> Self: ...
    def particles_in_sphere(
        self, center: onp.Array1D[np.floating], radius: float
    ) -> onp.AnyIntegerArray: ...
    def nn(self, nn: int | None = None) -> Generator[NeighborList]: ...
    def all_nn(self, nn: int | None = None) -> list[NeighborList]: ...
    @staticmethod
    def array_name_to_id(name: str) -> int: ...
    def set_array_ref(self, name: str, ar: onp.ArrayND[np.generic]) -> None: ...
    def get_array_ref(self, name: str) -> onp.ArrayND[np.generic]: ...
    def smooth_operation_to_id(self, name: str) -> int: ...
    def set_kernel(
        self, kernel: str | type[KernelBase] | KernelBase | None = None
    ) -> None: ...
    def populate(self, mode: str, nn: int | None) -> None: ...
    def sph_mean[T: np.generic](
        self, array: onp.ArrayND[T], nsmooth: int = 64
    ) -> onp.ArrayND[T]: ...
    def sph_dispersion[T: np.generic](
        self, array: onp.ArrayND[T], nsmooth: int = 64
    ) -> onp.ArrayND[T]: ...
    def sph_curl[T: np.floating](
        self, array: onp.Array2D[T] | SimArray[T], nsmooth: int = 64
    ) -> onp.Array2D[T]: ...
    def sph_divergence[T: np.floating](
        self, array: onp.Array2D[T] | SimArray[T], nsmooth: int = 64
    ) -> onp.Array1D[T]: ...
    def __del__(self) -> None: ...
