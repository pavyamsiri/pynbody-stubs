from typing import Any

# NOTE: Matplotlib's dynamically configured artist and keyword APIs are not precisely typed.
from ..array import SimArray as SimArray
from ..units import NoUnit as NoUnit
from ..util import deprecated as deprecated

def hist2d(
    x: Any,
    y: Any,
    weights: Any | None = None,
    values: Any | None = None,
    gridsize: Any = (100, 100),
    nbins: Any | None = None,
    x_logscale: bool = False,
    y_logscale: bool = False,
    x_range: Any | None = None,
    y_range: Any | None = None,
    use_kde: bool = False,
    kde_kwargs: Any | None = None,
    fill_value: Any | None = None,
    **kwargs: Any,
) -> Any: ...
def gauss_kde(*args: Any, **kwargs: Any) -> Any: ...
def make_contour_plot(
    arr: Any,
    xs: Any,
    ys: Any,
    x_range: Any | None = None,
    y_range: Any | None = None,
    nlevels: int = 20,
    logscale: bool = True,
    xlabel_display_log: bool = False,
    ylabel_display_log: bool = False,
    colorbar: bool = False,
    cmap: Any | None = None,
    vmin: Any | None = None,
    vmax: Any | None = None,
    plot_type: str = "contourf",
    colorbar_label: Any | None = None,
    colorbar_format: Any | None = None,
    **kwargs: Any,
) -> Any: ...
def fourier_map(
    sim: Any,
    nbins: int = 100,
    nmin: int = 1000,
    nphi: int = 100,
    mmin: int = 1,
    mmax: int = 7,
    rmax: int = 10,
    levels: Any = [0.01, 0.05, 0.1, 0.2],
    return_array: bool = False,
    **kwargs: Any,
) -> Any: ...
def prob_plot(
    x: Any,
    y: Any,
    weight: Any,
    nbins: Any = (100, 100),
    extent: Any | None = None,
    return_array: bool = False,
    **kwargs: Any,
) -> Any: ...
