from collections.abc import Sequence

import numpy as np
import optype.numpy as onp

__all__: list[str] = [
    "chained_slice",
    "concatenate_indexing",
    "index_before_slice",
    "indexing_length",
    "intersect_slices",
    "relative_slice",
]

type _SliceType = slice[int | None, int | None, int | None]
type _IndexArray = onp.AnyIntegerArray | Sequence[int]
type _IndexOrSlice = _IndexArray | _SliceType

def intersect_slices(
    s1: _SliceType, s2: _SliceType, array_length: int | None = None
) -> _SliceType: ...
def relative_slice(s_relative_to: _SliceType, s: _SliceType) -> _SliceType: ...
def chained_slice(s1: _SliceType, s2: _SliceType) -> _SliceType: ...
def index_before_slice(
    s: _SliceType, index: _IndexArray
) -> onp.Array[tuple[int], np.integer]: ...
def concatenate_indexing(
    i1: _IndexOrSlice | tuple[_IndexOrSlice],
    i2: _IndexOrSlice | tuple[_IndexOrSlice] | None,
) -> _IndexOrSlice: ...
def indexing_length(sl_or_ar: _IndexOrSlice) -> int: ...
