__all__: list[str] = [
    "CompositeUnit",
    "Fraction",
    "IrreducibleUnit",
    "NamedUnit",
    "NoUnit",
    "Unit",
    "UnitBase",
    "UnitsException",
    "get_item_with_unit",
    "has_unit",
    "has_units",
    "is_unit",
    "is_unit_like",
    "no_unit",
    "takes_arg_in_units",
    # dynamically-registered irreducible and named units
    "G",
    "GHz",
    "Gpc",
    "Gyr",
    "Hz",
    "J",
    "Jy",
    "K",
    "MHz",
    "MeV",
    "Mpc",
    "Msol",
    "Myr",
    "N",
    "Pa",
    "THz",
    "W",
    "a",
    "aform",
    "angst",
    "arcmin",
    "arcsec",
    "au",
    "c",
    "cm",
    "deg",
    "dyn",
    "eV",
    "erg",
    "g",
    "h",
    "hP",
    "k",
    "kHz",
    "keV",
    "kg",
    "km",
    "kpc",
    "kyr",
    "m",
    "m_e",
    "m_p",
    "mm",
    "nm",
    "pc",
    "rad",
    "s",
    "sr",
    "yr",
]

import abc
import fractions
from collections import defaultdict
from collections.abc import Callable, Sequence
from typing import Final, NoReturn, override

import numpy as np
import optype.numpy as onp

Fraction = fractions.Fraction

type _PowerLike = int | Fraction | tuple[int, int]
type _UnitConvertible = UnitBase | str | int | float
type _IndexLike = (
    int
    | slice[int | None, int | None, int | None]
    | onp.AnyIntegerArray
    | Sequence[int]
)

_registry: dict[str, UnitBase]
_default_units: dict[str, UnitBase]

class UnitsException(Exception): ...

class UnitBase(abc.ABC):
    _bases: list[UnitBase]
    _powers: list[int | Fraction]
    _scale: float
    @abc.abstractmethod
    def __init__(self) -> None: ...
    def __pow__(self, p: _PowerLike) -> UnitBase: ...
    def __truediv__(self, m: _UnitConvertible) -> UnitBase: ...
    def __rtruediv__(self, m: _UnitConvertible) -> UnitBase: ...
    def __div__(self, m: _UnitConvertible) -> UnitBase: ...
    def __rdiv__(self, m: _UnitConvertible) -> UnitBase: ...
    def __mul__(self, m: _UnitConvertible) -> UnitBase: ...
    def __rmul__(self, m: _UnitConvertible) -> UnitBase: ...
    def __add__(self, m: _UnitConvertible) -> UnitBase: ...
    def __sub__(self, m: _UnitConvertible) -> UnitBase: ...
    @override
    def __repr__(self) -> str: ...
    @override
    def __eq__(self, other: object) -> bool: ...
    @override
    def __ne__(self, other: object) -> bool: ...
    def __lt__(self, other: _UnitConvertible) -> bool: ...
    def __gt__(self, other: _UnitConvertible) -> bool: ...
    def __le__(self, other: _UnitConvertible) -> bool: ...
    def __ge__(self, other: _UnitConvertible) -> bool: ...
    def __neg__(self) -> UnitBase: ...
    def __float__(self) -> float: ...
    @override
    def __hash__(self) -> int: ...
    def copy(self) -> UnitBase: ...
    def _dimension_state(self) -> defaultdict[str, int]: ...
    def dimensionality_as_string(self) -> str: ...
    def simplify(self) -> UnitBase: ...
    @abc.abstractmethod
    def latex(self) -> str: ...
    def is_dimensionless(self) -> bool: ...
    def ratio(self, other: _UnitConvertible, **substitutions: float) -> float: ...
    def in_units(self, other: _UnitConvertible, **substitutions: float) -> float: ...
    @abc.abstractmethod
    def dimensionless_constant(self, **substitutions: float) -> float: ...
    @abc.abstractmethod
    def irrep(self) -> CompositeUnit | NoUnit: ...
    def _register_unit(self, st: str) -> None: ...
    def __deepcopy__(self, memo: dict[int, object]) -> UnitBase: ...
    def dimensional_project(
        self, basis_units: Sequence[_UnitConvertible]
    ) -> onp.Array[tuple[int], np.object_]: ...

class NoUnit(UnitBase):
    _no_unit: bool
    def __init__(self) -> None: ...
    @override
    def ratio(self, other: _UnitConvertible, **substitutions: float) -> float: ...
    @override
    def dimensional_project(
        self, basis_units: Sequence[_UnitConvertible]
    ) -> onp.Array[tuple[int], np.object_]: ...
    @override
    def is_dimensionless(self) -> bool: ...
    @override
    def irrep(self) -> NoUnit: ...
    @override
    def simplify(self) -> NoUnit: ...
    @override
    def __pow__(self, p: _PowerLike) -> NoUnit: ...
    @override
    def __div__(self, m: _UnitConvertible) -> NoUnit: ...
    @override
    def __rdiv__(self, m: _UnitConvertible) -> NoUnit: ...
    @override
    def __mul__(self, m: _UnitConvertible) -> NoUnit: ...
    @override
    def __rmul__(self, m: _UnitConvertible) -> NoUnit: ...
    @override
    def __repr__(self) -> str: ...
    @override
    def latex(self) -> str: ...
    @override
    def dimensionless_constant(self, **substitutions: float) -> NoReturn: ...

no_unit: Final[NoUnit]

def _resurrect_named_unit(
    unit_name: str, unit_latex: str | None, represents: UnitBase | str | None
) -> UnitBase: ...

class IrreducibleUnit(UnitBase):
    _st_rep: str
    def __init__(self, st: str) -> None: ...
    @override
    def __reduce__(self) -> tuple[Callable[..., UnitBase], tuple[str, None, None]]: ...
    @override
    def __str__(self) -> str: ...
    @override
    def latex(self) -> str: ...
    @override
    def irrep(self) -> CompositeUnit: ...
    @override
    def dimensionless_constant(self, **substitutions: float) -> float: ...

class NamedUnit(UnitBase):
    _st_rep: str
    _represents: UnitBase
    _latex: str
    def __init__(self, st: str, represents: UnitBase | str) -> None: ...
    @override
    def __reduce__(
        self,
    ) -> tuple[Callable[..., UnitBase], tuple[str, str | None, UnitBase]]: ...
    @override
    def __str__(self) -> str: ...
    @override
    def _dimension_state(self) -> defaultdict[str, int]: ...
    @override
    def latex(self) -> str: ...
    @override
    def irrep(self) -> CompositeUnit: ...
    @override
    def dimensionless_constant(self, **substitutions: float) -> float: ...

class CompositeUnit(UnitBase):
    _scale: float
    _bases: list[UnitBase]
    _powers: list[int | Fraction]
    def __init__(
        self, scale: float, bases: list[UnitBase], powers: list[int | Fraction]
    ) -> None: ...
    @override
    def latex(self) -> str: ...
    @override
    def __str__(self) -> str: ...
    @override
    def __float__(self) -> float: ...
    def _expand(self, expand_to_irrep: bool = False) -> None: ...
    def _gather(self) -> None: ...
    def __copy__(self) -> CompositeUnit: ...
    @override
    def simplify(self) -> CompositeUnit: ...
    @override
    def irrep(self) -> CompositeUnit: ...
    @override
    def is_dimensionless(self) -> bool: ...
    @override
    def dimensionless_constant(self, **substitutions: float) -> float: ...
    def _power_of(self, base: UnitBase) -> int | Fraction: ...

class Unit(UnitBase):
    def __new__(cls, s: _UnitConvertible) -> CompositeUnit: ...
    def __init__(self, s: _UnitConvertible) -> None: ...

def takes_arg_in_units[**P, R](
    *args: tuple[int | str, str], context_arg: int | None = None
) -> Callable[[Callable[P, R]], Callable[P, R]]: ...
def __is_clean_name(s: str) -> bool: ...
def has_unit(obj: object) -> bool: ...

has_units = has_unit

def get_item_with_unit(
    array: onp.Array[tuple[int], np.generic], item: _IndexLike
) -> onp.Array[tuple[int, ...], np.generic]: ...
def is_unit(obj: object) -> bool: ...
def is_unit_like(obj: object) -> bool: ...

# Named units
G: Final[NamedUnit]
GHz: Final[NamedUnit]
Gpc: Final[NamedUnit]
Gyr: Final[NamedUnit]
Hz: Final[NamedUnit]
J: Final[NamedUnit]
Jy: Final[NamedUnit]
K: Final[NamedUnit]
MHz: Final[NamedUnit]
MeV: Final[NamedUnit]
Mpc: Final[NamedUnit]
Msol: Final[NamedUnit]
Myr: Final[NamedUnit]
N: Final[NamedUnit]
Pa: Final[NamedUnit]
THz: Final[NamedUnit]
W: Final[NamedUnit]
a: Final[NamedUnit]
aform: Final[NamedUnit]
angst: Final[NamedUnit]
arcmin: Final[NamedUnit]
arcsec: Final[NamedUnit]
au: Final[NamedUnit]
c: Final[NamedUnit]
cm: Final[NamedUnit]
deg: Final[NamedUnit]
dyn: Final[NamedUnit]
eV: Final[NamedUnit]
erg: Final[NamedUnit]
g: Final[NamedUnit]
h: Final[NamedUnit]
hP: Final[NamedUnit]
k: Final[NamedUnit]
kHz: Final[NamedUnit]
keV: Final[NamedUnit]
kg: Final[NamedUnit]
km: Final[NamedUnit]
kpc: Final[NamedUnit]
kyr: Final[NamedUnit]
m: Final[NamedUnit]
m_e: Final[NamedUnit]
m_p: Final[NamedUnit]
mm: Final[NamedUnit]
nm: Final[NamedUnit]
pc: Final[NamedUnit]
rad: Final[NamedUnit]
s: Final[NamedUnit]
sr: Final[NamedUnit]
yr: Final[NamedUnit]
