from collections.abc import Callable
from typing import Literal, overload

type _Name = str | bytes
type _NameMap = dict[_Name, _Name]
type _AlternateMap = dict[str, list[_Name]]
type _Mapper = Callable[[_Name, bool], _Name]

@overload
def setup_name_maps(
    config_name: str,
    gadget_blocks: bool = False,
    with_alternates: Literal[False] = False,
) -> tuple[_NameMap, _NameMap]: ...
@overload
def setup_name_maps(
    config_name: str, gadget_blocks: bool, with_alternates: Literal[True]
) -> tuple[_NameMap, _NameMap, _AlternateMap]: ...
def name_map_function(name_map: _NameMap, rev_name_map: _NameMap) -> _Mapper: ...

class AdaptiveNameMapper:
    def __init__(
        self,
        config_name: str,
        gadget_blocks: bool = False,
        return_all_format_names: bool = False,
    ) -> None: ...
    def __call__(self, name: _Name, reverse: bool = False) -> _Name | list[_Name]: ...
