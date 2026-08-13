import pathlib
from collections.abc import Sequence
from os import PathLike
from typing import BinaryIO

import numpy as np
from numpy import typing as npt
from optype import numpy as onp

from ..family import Family
from .simsnap import SimSnap

type _Path = str | PathLike[str]
type _BlockName = str | bytes
type _ParticleCounts = onp.AnyIntegerArray | Sequence[int]
type _ParticleTypes = onp.Array1D[np.bool_]

N_TYPE: int
gtypes: str

def gadget_type(
    fam: Family | list[Family] | None,
) -> onp.AnyIntegerArray | list[int | np.integer]: ...

class _GadgetBlock:
    start: int
    length: int
    partlen: int
    data_type: npt.DTypeLike
    p_types: _ParticleTypes

    def __init__(
        self,
        start: int = 0,
        length: int = 0,
        partlen: int = 0,
        dtype: npt.DTypeLike = ...,
        p_types: _ParticleTypes = ...,
    ) -> None: ...

class _GadgetHeader:
    mass: onp.Array1D[np.float64]
    time: float
    redshift: float
    flag_sfr: bool
    flag_feedback: bool
    flag_cooling: bool
    num_files: int
    BoxSize: float
    Omega0: float
    OmegaLambda: float
    HubbleParam: float
    flag_stellarage: bool
    flag_metals: bool
    flag_entropy_instead_u: bool
    flag_doubleprecision: bool
    flag_ic_info: bool
    lpt_scalingfactor: float
    endian: str
    npart: onp.Array1D[np.uint32]
    npartTotal: onp.Array1D[np.int32]
    NallHW: onp.Array1D[np.int32]

    def __init__(
        self,
        npart: _ParticleCounts,
        mass: npt.ArrayLike,
        time: float,
        redshift: float,
        BoxSize: float,
        Omega0: float,
        OmegaLambda: float,
        HubbleParam: float,
        num_files: int = 1,
    ) -> None: ...
    def serialize(self) -> bytes: ...

class _GadgetFile:
    blocks: dict[bytes, _GadgetBlock]
    endian: str
    format2: bool
    block_names: list[bytes]
    extra: int
    header: _GadgetHeader

    def __init__(self, filename: _Path) -> None: ...
    def get_block_types(
        self, block: _GadgetBlock, npart: _ParticleCounts
    ) -> _ParticleTypes: ...
    def check_format(self, fd: BinaryIO) -> None: ...
    def read_block_foot(self, fd: BinaryIO) -> int: ...
    def read_block_head(self, fd: BinaryIO) -> tuple[_BlockName, int]: ...
    def get_block[T: np.generic](
        self, name: _BlockName, p_type: int, p_toread: int
    ) -> tuple[int, onp.Array1D[T]]: ...
    def get_block_parts(self, name: _BlockName, p_type: int) -> int: ...
    def get_start_part(self, name: _BlockName, p_type: int) -> int: ...
    def get_block_dims(self, name: _BlockName) -> int: ...
    def write_block(
        self,
        name: bytes,
        p_type: int,
        big_data: onp.ArrayND,
        filename: _Path | None = None,
    ) -> None: ...
    def add_file_block(
        self,
        name: _BlockName,
        blocksize: int,
        partlen: int = 4,
        dtype: npt.DTypeLike = ...,
        p_types: _ParticleTypes | None = None,
    ) -> None: ...
    def write_block_header(self, name: bytes, blocksize: int) -> bytes: ...
    def write_block_footer(self, name: _BlockName, blocksize: int) -> bytes: ...
    def write_header(
        self, head_in: _GadgetHeader, filename: _Path | None = None
    ) -> None: ...

class _GadgetWriteFile(_GadgetFile):
    header: _GadgetHeader
    endian: str
    format2: bool
    blocks: dict[bytes, _GadgetBlock]

    def __init__(
        self,
        filename: _Path,
        npart: _ParticleCounts,
        block_names: Sequence[_WriteBlock],
        header: _GadgetHeader,
        format2: bool = True,
    ) -> None: ...

class _WriteBlock:
    partlen: int
    dtype: npt.DTypeLike
    types: _ParticleTypes
    name: str

    def __init__(
        self,
        partlen: int = 4,
        dtype: npt.DTypeLike = ...,
        types: _ParticleTypes = ...,
        name: str = "    ",
    ) -> None: ...

class GadgetSnap(SimSnap):
    header: _GadgetHeader

    def __init__(
        self,
        filename: pathlib.Path,
        only_header: bool = False,
        must_have_paramfile: bool = False,
        ignore_cosmo: bool = False,
    ) -> None: ...
    def loadable_family_keys(self, fam: Family | None = None) -> list[str]: ...
    def loadable_keys(self, fam: Family | None = None) -> list[str]: ...
    def get_block_list(self) -> list[str]: ...
    def get_block_parts(self, name: str, family: Family) -> int: ...
    def check_headers(self, head1: _GadgetHeader, head2: _GadgetHeader) -> bool: ...
