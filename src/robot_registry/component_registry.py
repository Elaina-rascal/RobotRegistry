"""Dynamic storage with a typed public API."""

from __future__ import annotations

from typing import TypeVar, cast

from .component_key import ComponentKey

T = TypeVar("T")


class ComponentRegistry:
    """Register values under typed keys without predeclaring a schema.

    Each instance owns its data. Values are stored by reference. This class
    does not provide synchronization for concurrent mutation.
    """

    def __init__(self) -> None:
        # object is used only at the heterogeneous storage boundary. The same
        # ComponentKey instance and runtime validation preserve the key/value pairing.
        self._values: dict[object, object] = {}

    def reg(self, key: ComponentKey[T], value: T, *, replace: bool = False) -> None:
        """Register a value; replacing an existing value must be explicit."""
        self._check_key(key)
        key.validate(value)
        if key in self._values and not replace:
            raise KeyError(f"{key.name!r} is already registered; use replace=True")
        self._values[key] = value

    def get(self, key: ComponentKey[T]) -> T:
        """Return the value with its precise type, or raise KeyError."""
        self._check_key(key)
        try:
            return cast(T, self._values[key])
        except KeyError:
            raise KeyError(f"{key.name!r} is not registered") from None

    def has(self, key: ComponentKey[T]) -> bool:
        """Whether this specific key is registered, even if its value is None."""
        self._check_key(key)
        return key in self._values

    def __len__(self) -> int:
        return len(self._values)

    @staticmethod
    def _check_key(key: object) -> None:
        if not isinstance(key, ComponentKey):
            raise TypeError("key must be a ComponentKey instance, not a string or data class")
