---
name: modern-python-typing
description: Apply precise modern Python typing to source code and stub packages, including Python 3.12+ syntax, PEP 695 inline generics, overloads, protocols, and shaped/dtyped NumPy arrays with optype. Use when adding, reviewing, repairing, or modernizing annotations in Python modules, .pyi stubs, scientific Python APIs, NumPy-heavy code, or typing tests.
---

# Modern Python Typing

## Establish the contract

- Read the project instructions and typing configuration first.
- Determine the minimum supported Python version and dependency versions before choosing syntax.
- For stubs, inspect the installed runtime with `dir`, `type`, `inspect.signature`, `inspect.getattr_static`, and small safe examples. Treat runtime behavior as authoritative.
- Read implementation and tests to resolve branches, return types, array shapes, dtypes, accepted inputs, and public attributes.
- Preserve runtime parameter names, positional-only and keyword-only markers, defaults, properties, and descriptors.
- Type public contracts. Do not expose private implementation details merely because they are visible.

## Use modern syntax

- On Python 3.12+, use `type Alias = ...`, `X | Y`, built-in collections, and inline type parameters.
- Prefer `def identity[T](value: T) -> T` and `class Container[T]` over legacy `TypeVar` declarations.
- Bound type parameters narrowly, such as `T: np.generic`, when the implementation requires it.
- Use `Self`, `Protocol`, `overload`, `override`, `Literal`, `TypedDict`, and `ParamSpec` where they describe real behavior.
- Preserve callable signatures with `**P` rather than degrading them to `Callable[..., object]`.
- Annotate `**kwargs: T` as the type of each keyword value, not as `dict[str, T]`.
- Use overloads when an input controls the return type. Avoid large speculative overload sets for highly dynamic behavior.

## Avoid broad escape hatches

- Prefer a concrete domain type, protocol, union, or type parameter over `Any`.
- Prefer `object` only when arbitrary values are accepted and the implementation performs no type-specific operations.
- Use `Any` only when unrestricted dynamic behavior is part of the public contract or a dependency makes a sound type impractical.
- Do not use `Any` solely to break an import cycle or silence a checker.
- Do not weaken checker settings, add blanket ignores, or erase useful types to make validation pass.
- Keep an intentionally broad annotation local and document the reason outside source stubs when necessary.

## Type NumPy precisely

- Prefer `optype`; import it consistently with `from optype import numpy as onp`.
- Use `numpy.typing.ArrayLike` for genuinely broad NumPy-compatible inputs.
- Use `onp.Array0D`, `Array1D`, `Array2D`, `Array3D`, `ArrayND`, `AnyIntegerArray`, and `AnyBoolArray` to encode known dimensionality and dtype families.
- Use `np.ndarray[Shape, np.dtype[T]]` when defining or subclassing a concrete ndarray type requires native NumPy syntax.
- Preserve a dtype parameter through an operation only when runtime behavior preserves it.
- Model promotion explicitly when an operation changes dtype; do not claim preservation for convenience.
- Distinguish scalar NumPy returns, zero-dimensional arrays, ordinary ndarrays, subclasses, and unit-aware arrays.
- Probe representative integer, float32, float64, scalar, empty, and multidimensional inputs when behavior may vary.

## Write and validate stubs

- Keep `.pyi` files concise and use blank lines instead of explanatory prose.
- Re-export public names explicitly with `from .module import Name as Name`.
- Prefer direct symbol imports in annotations when package attributes are not guaranteed exports.
- Include public instance attributes created by `__init__` as well as methods visible on the class.
- Use typing fixtures with `assert_type` to exercise realistic calls from project tests and documentation.
- Check declarations and consumer usage with every checker configured by the project.
- Run the project formatter, import sorter, lint, type-check, and package-build commands before finishing.
- Review the final diff for stale ignores, accidental private API, imprecise arrays, and unrelated edits.

## Resolve checker disagreements

- First determine whether the annotation or checker interpretation is wrong.
- Prefer a formulation accepted by all configured checkers without losing the runtime contract.
- Isolate a genuine checker limitation with the narrowest error-specific suppression only when no sound portable formulation exists.
- Explain any configuration change or suppression with concrete evidence.
