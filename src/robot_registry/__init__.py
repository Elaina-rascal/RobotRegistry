"""Component types and a dynamic registry, independent of any robot data model."""

from .component_registry import ComponentRegistry
from .component_type import ComponentType

__all__ = ["ComponentRegistry", "ComponentType"]
