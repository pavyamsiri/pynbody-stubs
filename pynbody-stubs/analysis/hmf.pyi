from typing import Any

from .. import configuration as configuration
from .. import units as units
from .. import util as util
from . import cosmology as cosmology

logger: Any

class FieldFilter:
    def M_to_R(self, M: Any) -> Any: ...
    def R_to_M(self, R: Any) -> Any: ...
    @staticmethod
    def Wk(kR: Any) -> Any: ...

class TophatFilter(FieldFilter):
    gammaF: Any
    rho_bar: Any

    def __init__(self, context: Any) -> None: ...
    @staticmethod
    def Wk(kR: Any) -> Any: ...

class GaussianFilter(FieldFilter):
    gammaF: Any
    rho_bar: Any

    def __init__(self, context: Any) -> None: ...
    @staticmethod
    def Wk(kR: Any) -> Any: ...

class HarmonicStepFilter(FieldFilter):
    gammaF: Any
    rho_bar: Any

    def __init__(self, context: Any) -> None: ...
    @staticmethod
    def Wk(kR: Any) -> Any: ...

class PowerSpectrum:
    k: Any
    Pk_z0_unnormalised: Any
    min_k: Any
    max_k: Any

    def __init__(
        self,
        context: Any,
        filename: Any | None = None,
        k: Any | None = None,
        Pk: Any | None = None,
        log_interpolation: bool = True,
    ) -> None: ...
    def set_sigma8(self, sigma8: Any) -> Any: ...
    def get_sigma8(self) -> Any: ...
    def __call__(self, k: Any) -> Any: ...

class PowerSpectrumCAMB(PowerSpectrum):
    def __init__(
        self,
        context: Any,
        use_context: bool = True,
        camb_params: Any = {},
        log_interpolation: bool = True,
    ) -> None: ...

class BiasedPowerSpectrum(PowerSpectrum):
    min_k: Any
    max_k: Any
    k: Any
    Pk_z0_unnormalised: Any

    def __init__(self, bias: Any, pspec: Any) -> None: ...
    def __call__(self, k: Any) -> Any: ...

def variance(
    M_or_R: Any, f_filter: Any = ..., powspec: Any = ..., arg_is_R: bool = False
) -> Any: ...
def get_neffm(mass: Any, sigma: Any) -> Any: ...
def correlation(r: Any, powspec: Any = ...) -> Any: ...
def correlation_func(
    context: Any,
    log_r_min: int = -3,
    log_r_max: int = 2,
    delta_log_r: float = 0.2,
    pspec: Any = ...,
) -> Any: ...
def halo_mass_function(
    context: Any,
    log_M_min: float = 8.0,
    log_M_max: float = 15.0,
    delta_log_M: float = 0.1,
    kern: str = "ST",
    pspec: Any = ...,
    delta_crit: float = 1.686,
) -> Any: ...
def halo_bias(
    context: Any, M: Any, kern: str = "CK", pspec: Any = ..., delta_crit: float = 1.686
) -> Any: ...
def simulation_halo_mass_function(
    snapshot_or_cat: Any,
    log_M_min: float = 8.0,
    log_M_max: float = 15.0,
    delta_log_M: float = 0.1,
    masses: Any | None = None,
    mass_property: Any | None = None,
    calculate_err: bool = True,
    subsample_catalogue: Any | None = None,
) -> Any: ...
