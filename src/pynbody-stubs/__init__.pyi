__all__: list[str] = [
    "analysis",
    "array",
    "bridge",
    "chunk",
    "config",
    "config_parser",
    "configuration",
    "dependencytracker",
    "derived",
    "derived_array",
    "extern",
    "family",
    "filt",
    "gravity",
    "halo",
    "kdtree",
    "load",
    "logger",
    "new",
    "plot",
    "simdict",
    "snapshot",
    "sph",
    "sys",
    "transformation",
    "units",
    "util",
]

def new(
    n_particles: int = 0, order: object | None = None, class_=object | None, **families
) -> SimSnap: ...
