import pathlib
from typing import Any

from .. import array as array
from .. import config_parser as config_parser
from .. import family as family
from .. import units as units
from . import SimSnap as SimSnap
from . import namemapper as namemapper

N_TYPE: int
gtypes: Any

def gadget_type(fam: Any) -> Any: ...

class _GadgetBlock:
    start: Any
    length: Any
    partlen: Any
    data_type: Any
    p_types: Any

    def __init__(
        self,
        start: int = 0,
        length: int = 0,
        partlen: int = 0,
        dtype: Any = ...,
        p_types: Any = ...,
    ) -> None: ...

class _GadgetHeader:
    mass: Any
    time: Any
    redshift: Any
    flag_sfr: bool
    flag_feedback: bool
    flag_cooling: bool
    num_files: Any
    BoxSize: Any
    Omega0: Any
    OmegaLambda: Any
    HubbleParam: Any
    flag_stellarage: bool
    flag_metals: bool
    flag_entropy_instead_u: bool
    flag_doubleprecision: bool
    flag_ic_info: bool
    lpt_scalingfactor: float
    endian: str
    npart: Any
    npartTotal: Any
    NallHW: Any

    def __init__(
        self,
        npart: Any,
        mass: Any,
        time: Any,
        redshift: Any,
        BoxSize: Any,
        Omega0: Any,
        OmegaLambda: Any,
        HubbleParam: Any,
        num_files: int = 1,
    ) -> None: ...
    def serialize(self) -> Any: ...

class _GadgetFile:
    blocks: Any
    endian: str
    format2: bool
    block_names: Any
    extra: int
    header: Any

    def __init__(self, filename: Any) -> None: ...
    def get_block_types(self, block: Any, npart: Any) -> Any: ...
    def check_format(self, fd: Any) -> Any: ...
    def read_block_foot(self, fd: Any) -> Any: ...
    def read_block_head(self, fd: Any) -> Any: ...
    def get_block(self, name: Any, p_type: Any, p_toread: Any) -> Any: ...
    def get_block_parts(self, name: Any, p_type: Any) -> Any: ...
    def get_start_part(self, name: Any, p_type: Any) -> Any: ...
    def get_block_dims(self, name: Any) -> Any: ...
    def write_block(
        self, name: Any, p_type: Any, big_data: Any, filename: Any | None = None
    ) -> Any: ...
    def add_file_block(
        self,
        name: Any,
        blocksize: Any,
        partlen: int = 4,
        dtype: Any = ...,
        p_types: Any | None = None,
    ) -> Any: ...
    def write_block_header(self, name: Any, blocksize: Any) -> Any: ...
    def write_block_footer(self, name: Any, blocksize: Any) -> Any: ...
    def write_header(self, head_in: Any, filename: Any | None = None) -> Any: ...

class _GadgetWriteFile(_GadgetFile):
    header: Any
    endian: str
    format2: Any
    blocks: Any

    def __init__(
        self,
        filename: Any,
        npart: Any,
        block_names: Any,
        header: Any,
        format2: bool = True,
    ) -> None: ...

class _WriteBlock:
    partlen: Any
    dtype: Any
    types: Any
    name: Any

    def __init__(
        self, partlen: int = 4, dtype: Any = ..., types: Any = ..., name: str = "    "
    ) -> None: ...

class GadgetSnap(SimSnap):
    header: Any

    def __init__(
        self,
        filename: pathlib.Path,
        only_header: bool = False,
        must_have_paramfile: bool = False,
        ignore_cosmo: bool = False,
    ) -> None: ...
    def loadable_family_keys(self, fam: Any | None = None) -> Any: ...
    def loadable_keys(self, fam: Any | None = None) -> Any: ...
    def get_block_list(self) -> Any: ...
    def get_block_parts(self, name: Any, family: Any) -> Any: ...
    def check_headers(self, head1: Any, head2: Any) -> Any: ...
