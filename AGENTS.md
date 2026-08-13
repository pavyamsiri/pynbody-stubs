# Working on `pynbody-stubs`

Use the repository-local `$modern-python-typing` skill in
`.codex/skills/modern-python-typing/` for all annotation and stub work. The
rules below specialize that reusable typing workflow for this package.

## Scope

- Stub the public API of the installed `pynbody` version.
- Do not stub members whose names begin with `_`, unless a dunder method is part of normal Python behavior.
- Match runtime behavior rather than guessing from documentation alone.
- Keep changes focused. Do not complete unrelated modules merely because their runtime implementation is visible.
- Write little to no prose in `.pyi` files. Use blank lines to separate logical groups.

## Source layout

- The distribution is named `pynbody-stubs` and the import package being described is `pynbody`.
- Stub files live in the top-level `pynbody-stubs/` directory, following the PEP 561 stub-only package convention.
- Keep the stub module hierarchy aligned with the runtime `pynbody` hierarchy.
- Re-export public names explicitly with `from .module import Name as Name`.
- Do not list unavailable names in `__all__` as a substitute for defining or importing them.

## Runtime inspection

Use the project environment, which has the supported `pynbody` version installed:

```bash
.venv/bin/python
```

Useful inspection patterns include:

```python
import inspect
import pynbody

obj = pynbody.snapshot.SimSnap

dir(obj)
inspect.signature(obj)
inspect.getattr_static(obj, "attribute")
inspect.getfile(obj)
type(getattr(obj, "attribute"))
```

When inspecting an instance, create the smallest safe runtime object that exposes the relevant API. Check return types, shapes, dtypes, accepted inputs, defaults, properties, descriptors, and inherited members. Reading the installed source is useful for branches that cannot be established with `dir`, `type`, and signatures.

## Python typing style

- Target Python 3.13 and use modern syntax.
- Use `type Alias = ...` for aliases.
- Use inline type parameters such as `def func[T](...)` and `class Class[T](...)`.
- Use `X | Y`, built-in collections, `Self`, `Protocol`, `overload`, and `override` where appropriate.
- Preserve a callable's parameters with `ParamSpec` syntax such as `**P` instead of replacing them with `Callable[..., object]`.
- Use overloads when an argument controls the return type.
- Annotate `**kwargs: T` with the type of each keyword value, not `dict[str, T]`.
- Prefer `object` over `Any` when callers may pass an arbitrary value but the implementation does not perform unrestricted operations on it.
- Do not add ignores or weaken checker configuration to hide a new annotation error without documenting a concrete checker limitation.

## NumPy arrays

- Use `optype` for shaped and dtyped NumPy types rather than recreating an array type ecosystem locally.
- Import it consistently with `from optype import numpy as onp`.
- Use aliases such as `onp.Array0D`, `onp.Array1D`, `onp.Array2D`, `onp.Array3D`, `onp.ArrayND`, `onp.Array`, `onp.AnyIntegerArray`, and `onp.AnyBoolArray` when they express the runtime contract.
- Use `numpy.typing.ArrayLike` for genuinely broad NumPy-compatible inputs.
- Use `np.ndarray[Shape, np.dtype[T]]` when defining or subclassing a concrete ndarray type requires the native form.
- Bound dtype parameters with `T: np.generic`, or a narrower NumPy scalar hierarchy when the implementation requires it.
- Preserve dtype parameters through inputs and outputs when the operation preserves dtype.
- Encode known dimensionality. Do not annotate every array as `npt.NDArray` or `np.ndarray` when runtime behavior establishes a more precise shape.
- Do not claim dtype preservation for operations that promote or otherwise change dtype.
- Remember that `SimArray[T]` is the package's unit-aware ndarray type; use it instead of a plain ndarray when that is what runtime returns.

## Imports and circular dependencies

- Prefer direct symbol imports in annotations, for example `from ..array import SimArray`, when `from .. import array` would rely on a package attribute being exported.
- Alias imported modules when a class property or method has the same name, such as `_units` or `_family`.
- Keep circular imports visible to the type checkers. Avoid replacing useful types with `Any` solely to break a cycle.
- If the referenced module has not been stubbed yet, use the narrowest accurate existing protocol or base type. Do not invent a detailed public type that is not present at runtime.

## Signatures and behavior

- Match runtime parameter names because keyword calls and override compatibility depend on them.
- Match positional-only and keyword-only markers when runtime exposes them.
- Preserve runtime defaults, including mutable defaults when runtime actually exposes them.
- Use the narrowest accurate return type established by runtime inspection.
- Include public instance attributes created by `__init__`, not only methods returned by `dir(type)`.
- Distinguish properties from ordinary attributes and include setters where runtime permits assignment.
- For decorators, return the input callable type so its signature and return type are retained.
- For mapping-like APIs, use overloads to preserve default-value behavior and key-dependent return types.

## Validation

Clean imports and format the complete stub package with Ruff:

```bash
just format
```

Run formatting, lint, and every type checker across the complete stub package:

```bash
just check
```

Before committing, format and then run the complete validation suite:

```bash
just ready
```

Individual checks are available as:

```bash
just basedpyright
just basedmypy
just ty
just pyrefly
```

Ruff and all four type checkers must pass before finishing a change. Also run:

```bash
git diff --check
```

When changing package structure or build configuration, verify the wheel:

```bash
uv build --wheel
unzip -l dist/pynbody_stubs-*.whl
```

The wheel should contain the `pynbody-stubs/` package hierarchy.

## Change checklist

1. Inspect the installed runtime API.
2. Compare it with the existing stub and nearby style.
3. Add only public members in scope.
4. Preserve shapes, dtypes, callable signatures, and overload relationships.
5. Use `optype` and existing project types before defining new protocols or aliases.
6. Run `just ready` across all stubs.
7. Review the diff for unrelated changes, stale comments, and generated files.
