"""The association between a component type and its data class."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Generic, TypeVar

# Invariance is intentional: ComponentType[Position] must not widen to ComponentType[object]
# when a caller tries to register a value of an unrelated type.
T = TypeVar("T")


@dataclass(frozen=True, slots=True, eq=False)
class ComponentType(Generic[T]):
    """An immutable, identity-based component type bound to one runtime data class.

    Define each component type once and import it wherever needed. The name is derived
    from the data class for diagnostics, not lookup: two component types for the same
    class remain distinct.
    Only concrete classes supported by isinstance are accepted, not list[int]
    or other parameterized typing expressions.
    """

    data_type: type[T]

    def __post_init__(self) -> None:
        if not isinstance(self.data_type, type):
            raise TypeError("data_type must be a runtime class, such as Position")
        try:
            isinstance(None, self.data_type)
        except TypeError as exc:
            raise TypeError("data_type must support isinstance checks") from exc

    @property
    def name(self) -> str:
        """The data class name, generated without a separate name argument."""
        return self.data_type.__name__

    def validate(self, value: T) -> None:
        """Check the outer value's class; subclasses are accepted."""
        if not isinstance(value, self.data_type):
            raise TypeError(
                f"{self.name!r} expects {self.data_type.__qualname__}, "
                f"got {type(value).__qualname__}"
            )
