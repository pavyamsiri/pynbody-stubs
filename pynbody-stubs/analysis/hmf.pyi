import logging
from collections.abc import Callable, Sequence
from typing import overload, override

import numpy as np
from optype import numpy as onp

from ..array import SimArray
from ..halo import HaloCatalogue
from ..snapshot.simsnap import SimSnap

type _FloatArray = onp.Array1D[np.floating] | SimArray[np.floating]
type _Numeric = float | np.floating | _FloatArray
type _PowerSpectrumSpec = type[PowerSpectrum] | PowerSpectrum
type _FilterSpec = type[FieldFilter] | FieldFilter
type _Kernel = str | Callable[..., _Numeric]

logger: logging.Logger

class FieldFilter:
    gammaF: float
    rho_bar: float | np.floating
    def M_to_R(self, M: _Numeric) -> _Numeric: ...
    def R_to_M(self, R: _Numeric) -> _Numeric: ...
    @staticmethod
    def Wk(kR: _Numeric) -> _Numeric: ...

class TophatFilter(FieldFilter):
    def __init__(self, context: SimSnap) -> None: ...
    @staticmethod
    @override
    def Wk(kR: _Numeric) -> _Numeric: ...

class GaussianFilter(FieldFilter):
    def __init__(self, context: SimSnap) -> None: ...
    @staticmethod
    @override
    def Wk(kR: _Numeric) -> _Numeric: ...

class HarmonicStepFilter(FieldFilter):
    def __init__(self, context: SimSnap) -> None: ...
    @staticmethod
    @override
    def Wk(kR: _Numeric) -> _Numeric: ...

class PowerSpectrum:
    k: SimArray[np.float64]
    Pk_z0_unnormalised: SimArray[np.float64]
    min_k: np.float64
    max_k: np.float64
    def __init__(
        self,
        context: SimSnap,
        filename: str | None = None,
        k: onp.Array1D[np.floating] | None = None,
        Pk: onp.Array1D[np.floating] | None = None,
        log_interpolation: bool = True,
    ) -> None: ...
    def set_sigma8(self, sigma8: float) -> None: ...
    def get_sigma8(self) -> float: ...
    @overload
    def __call__(self, k: onp.Array1D[np.floating]) -> onp.Array1D[np.float64]: ...
    @overload
    def __call__(self, k: float | np.floating) -> np.float64: ...

class PowerSpectrumCAMB(PowerSpectrum):
    def __init__(
        self,
        context: SimSnap,
        use_context: bool = True,
        camb_params: dict[str, object] = {},
        log_interpolation: bool = True,
    ) -> None: ...

class BiasedPowerSpectrum(PowerSpectrum):
    def __init__(
        self,
        bias: float | Callable[[_Numeric], _Numeric],
        pspec: PowerSpectrum,
    ) -> None: ...
    @overload
    @override
    def __call__(self, k: onp.Array1D[np.floating]) -> onp.Array1D[np.float64]: ...
    @overload
    def __call__(self, k: float | np.floating) -> np.float64: ...

@overload
def variance(
    M_or_R: onp.Array1D[np.floating] | Sequence[float],
    f_filter: _FilterSpec = ...,
    powspec: _PowerSpectrumSpec = ...,
    arg_is_R: bool = False,
) -> SimArray[np.float64]: ...
@overload
def variance(
    M_or_R: float | np.floating,
    f_filter: _FilterSpec = ...,
    powspec: _PowerSpectrumSpec = ...,
    arg_is_R: bool = False,
) -> float: ...
def get_neffm(
    mass: onp.Array1D[np.floating], sigma: onp.Array1D[np.floating]
) -> onp.Array1D[np.float64]: ...
@overload
def correlation(
    r: onp.Array1D[np.floating] | Sequence[float],
    powspec: _PowerSpectrumSpec = ...,
) -> SimArray[np.float64]: ...
@overload
def correlation(r: float | np.floating, powspec: _PowerSpectrumSpec = ...) -> float: ...
def correlation_func(
    context: SimSnap,
    log_r_min: float = -3,
    log_r_max: float = 2,
    delta_log_r: float = 0.2,
    pspec: _PowerSpectrumSpec = ...,
) -> tuple[SimArray[np.float64], SimArray[np.float64]]: ...
def halo_mass_function(
    context: SimSnap,
    log_M_min: float = 8.0,
    log_M_max: float = 15.0,
    delta_log_M: float = 0.1,
    kern: _Kernel = "ST",
    pspec: _PowerSpectrumSpec = ...,
    delta_crit: float = 1.686,
) -> tuple[SimArray[np.float64], SimArray[np.float64], SimArray[np.float64]]: ...
def halo_bias(
    context: SimSnap,
    M: float | np.floating,
    kern: _Kernel = "CK",
    pspec: _PowerSpectrumSpec = ...,
    delta_crit: float = 1.686,
) -> float | np.floating: ...
def simulation_halo_mass_function(
    snapshot_or_cat: SimSnap | HaloCatalogue,
    log_M_min: float = 8.0,
    log_M_max: float = 15.0,
    delta_log_M: float = 0.1,
    masses: onp.Array1D[np.floating] | SimArray[np.floating] | None = None,
    mass_property: str | None = None,
    calculate_err: bool = True,
    subsample_catalogue: int | None = None,
) -> tuple[SimArray[np.float64], SimArray[np.float64], SimArray[np.float64]]: ...
