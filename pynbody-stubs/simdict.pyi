from collections.abc import Callable
from typing import override

class SimDict(dict[str, object]):
    @staticmethod
    def getter(f: Callable[[SimDict], object]) -> None: ...
    @staticmethod
    def setter(f: Callable[[SimDict, object], None]) -> None: ...
    @override
    def __getitem__(self, k: str) -> object: ...
    @override
    def __setitem__(self, k: str, v: object) -> None: ...

z: None
