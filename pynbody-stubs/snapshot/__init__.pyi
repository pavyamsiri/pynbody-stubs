from . import util as util
from .simsnap import SimSnap as SimSnap
from .subsnap import FamilySubSnap as FamilySubSnap
from .subsnap import IndexedSubSnap as IndexedSubSnap
from .subsnap import SubSnap as SubSnap

def load(filename: str, *args: object, **kwargs: object) -> SimSnap: ...
