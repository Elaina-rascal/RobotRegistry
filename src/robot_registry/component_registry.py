"""Dynamic storage with a typed public API."""

from __future__ import annotations

from typing import TypeVar, cast

from .component_type import ComponentType

T = TypeVar("T")


class ComponentRegistry:
    """Register values by component type without predeclaring a schema.

    Each instance owns its data. Values are stored by reference. This class
    does not provide synchronization for concurrent mutation.
    """

    def __init__(self) -> None:
        # object is used only at the heterogeneous storage boundary. The same
        # ComponentType instance and runtime validation preserve the component type/value pairing.
        self._values: dict[object, object] = {}

    def reg(self, component_type: ComponentType[T], value: T, *, replace: bool = False) -> None:
        """Register a value; replacing an existing value must be explicit."""
        self._check_component_type(component_type)
        component_type.validate(value)
        if component_type in self._values and not replace:
            raise KeyError(f"{component_type.name!r} is already registered; use replace=True")
        self._values[component_type] = value

    def get(self, component_type: ComponentType[T]) -> T:
        """Return the value with its precise type, or raise KeyError."""
        self._check_component_type(component_type)
        try:
            return cast(T, self._values[component_type])
        except KeyError:
            raise KeyError(f"{component_type.name!r} is not registered") from None

    def has(self, component_type: ComponentType[T]) -> bool:
        """Whether this specific component type is registered, even if its value is None."""
        self._check_component_type(component_type)
        return component_type in self._values

    def __len__(self) -> int:
        return len(self._values)

    @staticmethod
    def _check_component_type(component_type: object) -> None:
        if not isinstance(component_type, ComponentType):
            raise TypeError(
                "component_type must be a ComponentType instance, not a string or data class"
            )
