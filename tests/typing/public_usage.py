from typing import assert_type

import numpy as np
import pynbody
from optype import numpy as onp
from pynbody import gravity
from pynbody.analysis import angmom, morphology
from pynbody.array import SimArray
from pynbody.kdtree import KDTree, NeighborList
from pynbody.snapshot import SimSnap
from pynbody.sph import kernels
from pynbody.transformation import Transformation

snap = pynbody.new(dm=100, gas=50)
assert_type(snap, SimSnap)

sphere = pynbody.filt.Sphere(0.5)
combined = sphere & pynbody.filt.LowPass("mass", 5)
assert_type(sphere(snap), onp.Array1D[np.bool_])
assert_type(snap[combined], SimSnap)

potential, acceleration = gravity.direct(snap, np.zeros((1, 3)))
assert_type(potential, SimArray[np.float64])
assert_type(acceleration, SimArray[np.float64])
assert_type(gravity.all_direct(snap), None)
assert_type(gravity.midplane_rot_curve(snap, np.linspace(1, 10)), SimArray[np.float64])

assert_type(angmom.ang_mom_vec(snap), SimArray[np.float32] | SimArray[np.float64])
assert_type(angmom.spin_parameter(snap), float)
assert_type(angmom.faceon(snap), Transformation)
assert_type(morphology.decomp(snap), None)

kernel = kernels.create_kernel("wendlandc2")
assert_type(kernel, kernels.KernelBase)
assert_type(kernel.get_samples(), onp.Array1D[np.float32])

tree = KDTree(np.zeros((10, 3)), np.ones(10))
assert_type(tree.all_nn(4), list[NeighborList])
assert_type(tree.sph_mean(np.ones(10)), onp.ArrayND[np.float64])
