from typing import Any

import numpy as np
from optype import numpy as onp

class HaloParticleIndices:
    particle_index_list: Any
    particle_index_list_boundaries: Any

    def __init__(
        self,
        particle_ids: onp.AnyIntegerArray | None = None,
        boundaries: onp.Array2D[np.integer[Any]] | None = None,
    ) -> None: ...
    def get_particle_index_list_for_halo(self, halo_index: Any) -> Any: ...
    def get_halo_number_per_particle(
        self,
        sim_length: Any,
        number_mapper: Any,
        fill_value: int = -1,
        dtype: Any = ...,
    ) -> Any: ...
    def __len__(self) -> int: ...
