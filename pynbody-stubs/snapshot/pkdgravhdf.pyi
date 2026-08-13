from logging import Logger

from h5py import AttributeManager

from .gadgethdf import GadgetHDFSnap as GadgetHDFSnap
from .gadgethdf import _GadgetHdfMultiFileManager

logger: Logger

class _PkdgravHdfMultiFileManager(_GadgetHdfMultiFileManager):
    def get_cosmo_attrs(self) -> AttributeManager: ...

class PkdgravHDFSnap(GadgetHDFSnap): ...
