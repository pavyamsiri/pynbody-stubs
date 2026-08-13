import numpy as np
from numpy import typing as npt
from optype import numpy as onp

from .number_mapping import HaloNumberMapper

class HaloParticleIndices:
    particle_index_list: onp.AnyIntegerArray
    particle_index_list_boundaries: onp.Array2D[np.integer]

    def __init__(
        self,
        particle_ids: onp.AnyIntegerArray | None = None,
        boundaries: onp.Array2D[np.integer] | None = None,
    ) -> None: ...
    def get_particle_index_list_for_halo(
        self, halo_index: int
    ) -> onp.AnyIntegerArray: ...
    def get_halo_number_per_particle[T: np.integer = np.int_](
        self,
        sim_length: int,
        number_mapper: HaloNumberMapper | None,
        fill_value: int = -1,
        dtype: npt.DTypeLike = int,
    ) -> onp.Array1D[T]: ...
    def __len__(self) -> int: ...
