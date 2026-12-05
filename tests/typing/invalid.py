"""Deliberately invalid: all four marked lines must fail static checking."""

from dataclasses import dataclass

from robot_registry import ComponentRegistry, ComponentType


@dataclass
class Position:
    x: float


@dataclass
class Velocity:
    x: float


POSITION = ComponentType(Position)
robot = ComponentRegistry()

robot.reg(POSITION, Velocity(1.0))  # EXPECT_ERROR
wrong: Velocity = robot.get(POSITION)  # EXPECT_ERROR
robot.reg("position", Position(1.0))  # EXPECT_ERROR
wide: ComponentType[object] = POSITION  # EXPECT_ERROR
