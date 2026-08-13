import numpy as np

from ..array import SimArray
from ..snapshot.simsnap import SimSnap

def calculate(
    sim: SimSnap, ion: str = "hi", selfshield: bool = False
) -> SimArray[np.float32] | SimArray[np.float64]: ...
