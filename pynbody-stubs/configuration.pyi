from configparser import ConfigParser
from typing import TypedDict

SphConfig = TypedDict(
    "SphConfig",
    {"smooth-particles": int, "tree-leafsize": int, "kernel": str},
)
Config = TypedDict(
    "Config",
    {
        "centering-scheme": str,
        "snap-class-priority": list[str],
        "halo-class-priority": list[str],
        "default-cosmology": dict[str, float],
        "sph": SphConfig,
        "threading": str,
        "number_of_threads": int,
        "gravity_calculation_mode": str,
        "disk-fit-function": str,
        "image-default-resolution": int,
        "image-default-nside": int,
    },
)

def set_logging_level(level: int | str = ...) -> None: ...

config_parser: ConfigParser
config: Config
logger: None
