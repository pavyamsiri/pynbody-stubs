from ..snapshot.simsnap import SimSnap
from ..units import UnitBase

def estimate_jcirc_from_energy(
    h: SimSnap, particles_per_bin: int = 1000, quantile: float = 0.99
) -> None: ...
def estimate_jcirc_from_rotation_curve(
    h: SimSnap, particles_per_bin: int = 1000
) -> None: ...
def decomp(
    h: SimSnap,
    aligned: bool = False,
    j_disk_min: float = 0.8,
    j_disk_max: float = 1.1,
    E_cut: float | str | UnitBase | None = None,
    j_circ_from_r: bool = False,
    angmom_size: str = "3 kpc",
    particles_per_bin: int = 500,
) -> None: ...
