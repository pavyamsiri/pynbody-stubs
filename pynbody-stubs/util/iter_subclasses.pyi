from collections.abc import Iterable

__all__: list[str] = ["IterableSubclasses"]

class IterableSubclasses:
    @classmethod
    def iter_subclasses(cls) -> Iterable[type]: ...
    @classmethod
    def iter_subclasses_with_priority(
        cls, priority: Iterable[str | type]
    ) -> Iterable[type]: ...
