import logging
from collections.abc import Callable, Sequence
from typing import Literal, TypedDict, overload

import numpy as np
from optype import numpy as onp

from ..array import SimArray
from ..family import Family
from ..snapshot.simsnap import SimSnap
from ..units import UnitBase

type _FloatSimArray = SimArray[np.float32] | SimArray[np.float64]
type _FloatArray = onp.Array1D[np.float32] | onp.Array1D[np.float64]
type _ProfileArray = _FloatSimArray | _FloatArray
type _ProfileValue = _ProfileArray | onp.Array1D[np.int64] | FourierProfile
type _Length = float | np.floating | str | UnitBase
type _ProfileFunction[T] = Callable[[Profile], T]

class FourierProfile(TypedDict):
    c: onp.Array2D[np.complex128]
    c_delta: onp.Array2D[np.complex128]
    amp: onp.Array2D[np.float64]
    phi: onp.Array2D[np.float64]
    dphi_dt: _FloatSimArray

class Profile:
    sim: SimSnap
    type: Literal["lin", "log", "equaln"]
    ndim: int
    max: float | np.floating
    min: float | np.floating
    nbins: int
    binind: list[onp.AnyIntegerArray]
    partbin: onp.AnyIntegerArray
    def __init__(
        self,
        sim: SimSnap,
        load_from_file: bool = False,
        ndim: int = 2,
        type: Literal["lin", "log", "equaln"] = "lin",
        calc_x: Callable[[SimSnap], _FloatSimArray] | None = None,
        weight_by: str = "mass",
        **kwargs: object,
    ) -> None: ...
    def __len__(self) -> int: ...
    @overload
    def __getitem__(self, name: Literal["fourier"]) -> FourierProfile: ...
    @overload
    def __getitem__(
        self, name: Literal["bin_edges", "rbins", "dr"]
    ) -> _FloatSimArray: ...
    @overload
    def __getitem__(
        self, name: Literal["n", "npart_bins"]
    ) -> onp.Array1D[np.int64]: ...
    @overload
    def __getitem__(self, name: str) -> _ProfileValue: ...
    def __setitem__(self, name: str, item: _ProfileValue) -> None: ...
    def __delitem__(self, name: str) -> None: ...
    def keys(self) -> list[str]: ...
    def derivable_keys(self) -> list[str]: ...
    def families(self) -> list[Family]: ...
    def create_particle_array(
        self,
        profile_name: str,
        particle_name: str | None = None,
        log_x_interpolation: bool | None = None,
        log_y_interpolation: bool | None = None,
        target_simulation: SimSnap | None = None,
    ) -> None: ...
    def write(self) -> None: ...
    @staticmethod
    def profile_property[T](fn: _ProfileFunction[T]) -> _ProfileFunction[T]: ...

def weight_fn(pro: Profile, weight_by: str | None = None) -> _FloatSimArray: ...
def mass(pro: Profile) -> _FloatSimArray: ...
def density(pro: Profile) -> _FloatSimArray: ...
def fourier(
    pro: Profile, delta_t: str = "0.1 Myr", phi_bins: int = 100
) -> FourierProfile: ...
def pattern_frequency(pro: Profile) -> _FloatSimArray: ...
def mass_enc(pro: Profile) -> _FloatSimArray: ...
def density_enc(pro: Profile) -> _FloatSimArray: ...
def dyntime(pro: Profile) -> _FloatSimArray: ...
def g_spherical(pro: Profile) -> _FloatSimArray: ...
def rotation_curve_spherical(pro: Profile) -> _FloatSimArray: ...
def j_circ(pro: Profile) -> _FloatSimArray: ...
def v_circ(pro: Profile, grav_sim: SimSnap | None = None) -> _FloatSimArray: ...
def v_circ_total(pro: Profile) -> _FloatSimArray: ...
def E_circ(pro: Profile) -> _FloatSimArray: ...
def pot(pro: Profile) -> _FloatSimArray: ...
def omega(pro: Profile) -> _FloatSimArray: ...
def kappa(pro: Profile) -> _FloatSimArray: ...
def beta(pro: Profile) -> _FloatSimArray: ...
def magnitudes(pro: Profile, band: str = "v") -> _FloatSimArray: ...
def sb(pro: Profile, band: str = "v") -> _FloatSimArray: ...
def Q(pro: Profile) -> _FloatSimArray: ...
def X(pro: Profile) -> _FloatSimArray: ...
def jtot(pro: Profile) -> onp.Array1D[np.float64]: ...
def j_theta(pro: Profile) -> _FloatSimArray: ...
def j_phi(pro: Profile) -> onp.Array1D[np.float64]: ...

logger: logging.Logger

class InclinedProfile(Profile):
    angle: float
    def __init__(
        self,
        sim: SimSnap,
        angle: float,
        load_from_file: bool = False,
        ndim: int = 2,
        type: Literal["lin", "log", "equaln"] = "lin",
        **kwargs: object,
    ) -> None: ...

class VerticalProfile(Profile):
    rmin: float | UnitBase
    rmax: float | UnitBase
    zmax: float | UnitBase
    def __init__(
        self,
        sim: SimSnap,
        rmin: _Length,
        rmax: _Length,
        zmax: _Length,
        load_from_file: bool = False,
        ndim: int = 3,
        type: Literal["lin", "log", "equaln"] = "lin",
        **kwargs: object,
    ) -> None: ...

class QuantileProfile(Profile):
    quantiles: Sequence[float]
    qweights: onp.Array1D[np.floating] | SimArray[np.floating] | None
    def __init__(
        self,
        sim: SimSnap,
        q: Sequence[float] = (0.16, 0.5, 0.84),
        weights: onp.Array1D[np.floating] | SimArray[np.floating] | None = None,
        load_from_file: bool = False,
        ndim: int = 3,
        type: Literal["lin", "log", "equaln"] = "lin",
        **kwargs: object,
    ) -> None: ...
