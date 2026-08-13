from typing import Final, Self
from collections.abc import Generator

__all__: list[str] = [
    "Family",
    "bh",
    "cloud",
    "cloud_tracer",
    "debris",
    "debris_tracer",
    "dm",
    "dm_tracer",
    "family_names",
    "gas",
    "gas_tracer",
    "get_family",
    "neutrino",
    "star",
    "star_tracer",
]

def family_names(with_aliases: bool = False) -> list[str]: ...
def get_family(name: str | Family, create: bool = False) -> Family: ...

class Family:
    def __init__(self, name: str, aliases: list[str] = []) -> None: ...
    def __iter__(self) -> Generator[Self]: ...
    def __cmp__(self, other: object) -> bool: ...
    def __lt__(self, other: object) -> bool: ...

bh: Final[Family]
cloud: Final[Family]
cloud_tracer: Final[Family]
debris: Final[Family]
debris_tracer: Final[Family]
dm: Final[Family]
dm_tracer: Final[Family]
gas: Final[Family]
gas_tracer: Final[Family]
neutrino: Final[Family]
star: Final[Family]
star_tracer: Final[Family]
