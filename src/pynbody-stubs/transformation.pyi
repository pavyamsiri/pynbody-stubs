import abc
from types import TracebackType
from typing import Self, override

import numpy as np
from numpy import typing as npt
from optype import numpy as onp

from .family import Family
from .snapshot.simsnap import SimSnap

__all__: list[str] = [
    "GenericRotation",
    "GenericTranslation",
    "NullTransformation",
    "Rotation",
    "Transformable",
    "Transformation",
    "TransformationException",
    "inverse_translate",
    "inverse_v_translate",
    "inverse_xv_translate",
    "null",
    "transform",
    "translate",
    "v_translate",
    "xv_translate",
]

type _Float = float | np.floating

class TransformationException(Exception): ...

class Transformable:
    def __init__(self) -> None: ...
    def current_transformation(self) -> Transformation | None: ...
    def translate(self, offset: npt.ArrayLike) -> GenericTranslation: ...
    def offset_velocity(self, offset: npt.ArrayLike) -> GenericTranslation: ...
    def rotate_x(self, angle: _Float) -> Rotation: ...
    def rotate_y(self, angle: _Float) -> Rotation: ...
    def rotate_z(self, angle: _Float) -> Rotation: ...
    def rotate(
        self,
        matrix: onp.Array2D[np.float32 | np.float64],
        description: str | None = None,
    ) -> Rotation: ...
    def transform(self, matrix: onp.Array2D[np.float32 | np.float64]) -> Rotation: ...
    def apply_transformation_to_array(
        self, array_name: str, family: Family | None = None
    ) -> None: ...

class Transformation(Transformable, abc.ABC):
    def __init__(self, f: Transformable, description: str | None = None) -> None: ...
    def set_description(self, description: str) -> Self: ...
    def apply_to(self, f: SimSnap) -> SimSnap: ...
    def apply_inverse_to(self, f: SimSnap) -> SimSnap: ...
    def revert(self) -> None: ...
    @override
    def apply_transformation_to_array(
        self, array_name: str, family: Family | None = None
    ) -> None: ...
    def __enter__(self) -> Self: ...
    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_value: BaseException | None,
        traceback: TracebackType | None,
        /,
    ) -> None: ...

class NullTransformation(Transformation):
    def __init__(self, f: Transformable) -> None: ...

class GenericTranslation(Transformation):
    def __init__(
        self,
        f: Transformable,
        arname: str,
        shift: npt.ArrayLike,
        description: str | None = None,
    ) -> None: ...

class Rotation(Transformation):
    def __init__(
        self,
        f: SimSnap,
        matrix: onp.Array2D[np.float32 | np.float64],
        ortho_tol: float = 1.0e-8,
        description: str | None = None,
    ) -> None: ...

GenericRotation = Rotation

# Deprecated
def translate(f: Transformable, shift: npt.ArrayLike) -> GenericTranslation: ...
def inverse_translate(f: Transformable, shift: npt.ArrayLike) -> GenericTranslation: ...
def v_translate(f: Transformable, shift: npt.ArrayLike) -> GenericTranslation: ...
def inverse_v_translate(
    f: Transformable, shift: npt.ArrayLike
) -> GenericTranslation: ...
def xv_translate(
    f: Transformable, x_shift: npt.ArrayLike, v_shift: npt.ArrayLike
) -> GenericTranslation: ...
def inverse_xv_translate(
    f: Transformable, x_shift: npt.ArrayLike, v_shift: npt.ArrayLike
) -> GenericTranslation: ...
def transform(
    f: Transformable, matrix: onp.Array2D[np.float32 | np.float64]
) -> Rotation: ...
def null(f: Transformable) -> NullTransformation: ...
