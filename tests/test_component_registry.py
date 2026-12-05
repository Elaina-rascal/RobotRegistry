from dataclasses import FrozenInstanceError, dataclass
from typing import Any

import pytest

from robot_registry import ComponentRegistry, ComponentType


@dataclass(frozen=True)
class Position:
    x: float


@dataclass(frozen=True)
class Velocity:
    x: float


POSITION = ComponentType(Position)
VELOCITY = ComponentType(Velocity)


def test_mixed_values_and_instance_isolation() -> None:
    robot = ComponentRegistry()
    position, velocity = Position(1.0), Velocity(0.5)
    robot.reg(POSITION, position)
    robot.reg(VELOCITY, velocity)
    assert robot.get(POSITION) is position
    assert robot.get(VELOCITY) is velocity
    assert len(robot) == 2
    assert not ComponentRegistry().has(POSITION)


def test_wrong_value_from_untyped_code_does_not_mutate_storage() -> None:
    robot = ComponentRegistry()
    robot.reg(POSITION, Position(1.0))
    untyped_robot: Any = robot
    with pytest.raises(TypeError, match="expects Position, got Velocity"):
        untyped_robot.reg(POSITION, Velocity(2.0), replace=True)
    assert robot.get(POSITION) == Position(1.0)


def test_duplicate_requires_explicit_replace() -> None:
    robot = ComponentRegistry()
    robot.reg(POSITION, Position(1.0))
    with pytest.raises(KeyError, match="already registered"):
        robot.reg(POSITION, Position(2.0))
    assert robot.get(POSITION) == Position(1.0)
    robot.reg(POSITION, Position(3.0), replace=True)
    assert robot.get(POSITION) == Position(3.0)


def test_component_types_for_same_data_type_do_not_collide() -> None:
    robot = ComponentRegistry()
    plugin_position = ComponentType(Position)
    plugin_velocity = ComponentType(Velocity)
    assert POSITION.name == plugin_position.name == "Position"
    assert plugin_velocity.name == "Velocity"
    robot.reg(POSITION, Position(1.0))
    robot.reg(plugin_position, Position(2.0))
    robot.reg(plugin_velocity, Velocity(3.0))
    assert robot.get(POSITION) == Position(1.0)
    assert robot.get(plugin_position) == Position(2.0)
    assert robot.get(plugin_velocity) == Velocity(3.0)


def test_remove_and_missing_key() -> None:
    robot = ComponentRegistry()
    with pytest.raises(KeyError, match="not registered"):
        robot.get(POSITION)
    robot.reg(POSITION, Position(1.0))
    assert robot.unregister(POSITION) == Position(1.0)
    assert not robot.has(POSITION)
    assert len(robot) == 0
    with pytest.raises(KeyError, match="not registered"):
        robot.unregister(POSITION)


def test_none_is_a_registered_value() -> None:
    nothing = ComponentType(type(None))
    robot = ComponentRegistry()
    robot.reg(nothing, None)
    assert robot.has(nothing)
    assert robot.get(nothing) is None
    assert robot.unregister(nothing) is None


def test_component_type_is_immutable() -> None:
    with pytest.raises(FrozenInstanceError):
        setattr(POSITION, "data_type", Velocity)


def test_invalid_component_type_definition() -> None:
    invalid_class: Any = list[int]
    with pytest.raises(TypeError, match="runtime class"):
        ComponentType(invalid_class)


@pytest.mark.parametrize("method", ["reg", "get", "has", "unregister"])
def test_strings_cannot_be_used_as_component_types(method: str) -> None:
    robot: Any = ComponentRegistry()
    with pytest.raises(TypeError, match="component_type must be a ComponentType"):
        if method == "reg":
            robot.reg("position", Position(1.0))
        else:
            getattr(robot, method)("position")


def test_subclass_values_are_supported() -> None:
    @dataclass(frozen=True)
    class NamedPosition(Position):
        name: str

    robot = ComponentRegistry()
    value = NamedPosition(1.0, "home")
    robot.reg(POSITION, value)
    assert robot.get(POSITION) is value
