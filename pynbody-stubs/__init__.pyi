from configparser import ConfigParser

from . import analysis as analysis
from . import family as family
from . import filt as filt
from . import gravity as gravity
from . import halo as halo
from . import plot as plot
from . import sph as sph
from . import units as units
from .configuration import Config
from .family import Family as Family
from .snapshot import load as load
from .snapshot.simsnap import SimSnap

config: Config
config_parser: ConfigParser

def new(
    n_particles: int = 0,
    order: object | None = None,
    class_: type[SimSnap] | None = None,
    **families: int,
) -> SimSnap: ...
