from typing import Any

from .. import config_parser as config_parser
from .. import family as family
from .. import units as units
from .gadgethdf import GadgetHDFSnap as GadgetHDFSnap
from .gadgethdf import _GadgetHdfMultiFileManager

logger: Any

class _PkdgravHdfMultiFileManager(_GadgetHdfMultiFileManager):
    def get_cosmo_attrs(self) -> Any: ...

class PkdgravHDFSnap(GadgetHDFSnap): ...
