from typing import Any

# NOTE: Matplotlib's dynamically configured artist and keyword APIs are not precisely typed.
from ..analysis import angmom as angmom
from ..analysis import profile as profile
from ..transformation import NullTransformation as NullTransformation
from ..units import Unit as Unit
from .generic import hist2d as hist2d

logger: Any

def rho_T(
    sim: Any,
    rho_units: Any | None = None,
    rho_range: Any | None = None,
    t_range: Any | None = None,
    two_phase: str = "split",
    **kwargs: Any,
) -> Any: ...
