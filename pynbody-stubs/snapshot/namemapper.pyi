from typing import Any

from .. import config_parser as config_parser

def setup_name_maps(
    config_name: Any, gadget_blocks: bool = False, with_alternates: bool = False
) -> Any: ...
def name_map_function(name_map: Any, rev_name_map: Any) -> Any: ...

class AdaptiveNameMapper:
    def __init__(
        self,
        config_name: Any,
        gadget_blocks: bool = False,
        return_all_format_names: bool = False,
    ) -> None: ...
    def __call__(self, name: Any, reverse: bool = False) -> Any: ...
