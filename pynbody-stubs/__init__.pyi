from .snapshot.simsnap import SimSnap

def new(
    n_particles: int = 0,
    order: object | None = None,
    class_: type[SimSnap] | None = None,
    **families: int,
) -> SimSnap: ...
