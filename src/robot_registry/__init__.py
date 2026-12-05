"""Typed keys and a dynamic registry, independent of any robot data model."""

from .component_key import ComponentKey
from .component_registry import ComponentRegistry

__all__ = ["ComponentRegistry", "ComponentKey"]
