from typing import Any

# NOTE: Matplotlib's dynamically configured artist and keyword APIs are not precisely typed.
import matplotlib.quiver

from ..analysis import cosmology as cosmology

def add_redshift_axis(
    sim: Any, labelzs: Any = [0.0, 0.2, 0.5, 1.0, 1.5, 2.0, 3.0, 5.0]
) -> Any: ...
def fast_kde(
    x: Any,
    y: Any,
    kern_nx: Any | None = None,
    kern_ny: Any | None = None,
    gridsize: Any = (100, 100),
    extents: Any | None = None,
    nocorrelation: bool = False,
    weights: Any | None = None,
    norm: bool = False,
    **kwargs: Any,
) -> Any: ...

class PynbodyQuiverKey(matplotlib.quiver.QuiverKey):
    boxfacecolor: Any
    boxedgecolor: Any
    fancybox: Any

    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
    def draw(self, renderer: Any) -> Any: ...
