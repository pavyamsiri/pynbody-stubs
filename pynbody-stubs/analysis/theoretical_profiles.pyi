import abc
from typing import Self, override

import numpy as np
from numpy import typing as npt
from optype import numpy as onp

from ..array import SimArray

type _Scalar = float | np.floating
type _Parameter = _Scalar | SimArray[np.floating]
type _Result = np.floating | onp.ArrayND[np.floating] | SimArray[np.floating]
type _Parameters = onp.Array1D[np.float64]
type _Covariance = onp.Array2D[np.float64]
type _Bounds = tuple[list[_Scalar], list[_Scalar]]

class AbstractBaseProfile(abc.ABC):
    def __init__(self) -> None: ...
    @classmethod
    @abc.abstractmethod
    def parameter_bounds(
        cls, r_values: npt.ArrayLike, rho_values: npt.ArrayLike
    ) -> _Bounds: ...
    @abc.abstractmethod
    def logarithmic_slope(self, radius: _Parameter | npt.ArrayLike) -> _Result: ...
    @abc.abstractmethod
    def enclosed_mass(self, radius: _Parameter | npt.ArrayLike) -> _Result: ...
    @classmethod
    def fit(
        cls,
        radial_data: npt.ArrayLike,
        profile_data: npt.ArrayLike,
        profile_err: npt.ArrayLike | None = None,
        use_analytical_jac: bool = True,
        guess: npt.ArrayLike | None = None,
        verbose: int = 0,
        return_profile: bool = True,
    ) -> tuple[Self | _Parameters, _Covariance]: ...
    def __getitem__(self, item: str) -> _Parameter: ...
    def __setitem__(self, key: str, value: _Parameter) -> None: ...
    def __delitem__(self, key: str) -> None: ...
    def keys(self) -> list[str]: ...
    def __contains__(self, item: object) -> bool: ...

class NFWProfile(AbstractBaseProfile):
    def __init__(
        self,
        density_scale_radius: _Parameter | None = None,
        scale_radius: _Parameter | None = None,
        halo_radius: _Parameter | None = None,
        concentration: _Parameter | None = None,
        halo_mass: _Parameter | None = None,
    ) -> None: ...
    @classmethod
    @override
    def parameter_bounds(
        cls, r_values: npt.ArrayLike, rho_values: npt.ArrayLike
    ) -> _Bounds: ...
    def jacobian(
        self, radius: _Parameter | npt.ArrayLike
    ) -> onp.Array2D[np.floating]: ...
    def __call__(self, radius: _Parameter | npt.ArrayLike) -> _Result: ...
    @override
    def enclosed_mass(self, radius: _Parameter | npt.ArrayLike) -> _Result: ...
    @override
    def logarithmic_slope(self, radius: _Parameter | npt.ArrayLike) -> _Result: ...

def NFWprofile(
    density_scale_radius: _Parameter | None = None,
    scale_radius: _Parameter | None = None,
    halo_radius: _Parameter | None = None,
    concentration: _Parameter | None = None,
    halo_mass: _Parameter | None = None,
) -> NFWProfile: ...
