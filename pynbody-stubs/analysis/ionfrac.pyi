import abc
from collections.abc import Mapping
from logging import Logger
from os import PathLike
from typing import Self, override

import numpy as np
from numpy import typing as npt
from optype import numpy as onp

from .. import util as util
from ..snapshot.simsnap import SimSnap

logger: Logger

type _Path = str | PathLike[str]
type _Range = tuple[float, float]
type _FloatArray1D = onp.Array1D[np.float64]

class IonFractionTableBase(abc.ABC):
    @abc.abstractmethod
    def __init__(self) -> None: ...
    @abc.abstractmethod
    def calculate(self, simulation: SimSnap, ion: str = "ovi") -> _FloatArray1D: ...

class IonFractionTable(IonFractionTableBase):
    def __init__(
        self,
        redshift_values: npt.ArrayLike,
        log_temp_values: npt.ArrayLike,
        log_den_values: npt.ArrayLike,
        tables: Mapping[str, npt.ArrayLike],
    ) -> None: ...
    @override
    def calculate(self, simulation: SimSnap, ion: str = "ovi") -> _FloatArray1D: ...
    def save(self, filename: _Path) -> None: ...
    def plot(self, ion: str = "ovi", redshift: float = 0.0) -> None: ...
    @classmethod
    def load(cls, filename: _Path) -> Self: ...
    @classmethod
    def from_cloudy(
        cls,
        cloudy_path: _Path,
        table: str = "hm12",
        redshift_range: _Range = (0, 15),
        num_redshifts: int = 10,
        log_temp_range: _Range = (2.0, 8.0),
        num_temps: int = 10,
        log_den_range: _Range = (-8.0, 2.0),
        num_dens: int = 10,
    ) -> Self: ...

class V1IonFractionTable(IonFractionTableBase):
    def __init__(self, filename: _Path | None = None) -> None: ...
    @override
    def calculate(self, simulation: SimSnap, ion: str = "ovi") -> _FloatArray1D: ...

class V1DuffyIonFractionTable(V1IonFractionTable):
    def __init__(self, selfshield: bool = False) -> None: ...
    @override
    def calculate(self, simulation: SimSnap, ion: str = "ovi") -> _FloatArray1D: ...

class IonTableContext(util.SettingControl):
    def __init__(self, ion_table: IonFractionTableBase) -> None: ...

def get_current_ion_table() -> IonFractionTableBase: ...
def use_custom_ion_table(
    path_or_table: _Path | IonFractionTableBase,
) -> IonTableContext: ...
def calculate(sim: SimSnap, ion: str = "OVI") -> _FloatArray1D: ...
