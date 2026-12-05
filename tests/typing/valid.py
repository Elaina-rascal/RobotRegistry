"""These assignments must pass a strict static type check."""

from dataclasses import dataclass
from typing import Final

from robot_registry import ComponentKey, ComponentRegistry


@dataclass
class Position:
    x: float


@dataclass
class Velocity:
    x: float


POSITION: Final[ComponentKey[Position]] = ComponentKey("position", Position)
VELOCITY: Final[ComponentKey[Velocity]] = ComponentKey("velocity", Velocity)

robot = ComponentRegistry()
robot.reg(POSITION, Position(1.0))
robot.reg(VELOCITY, Velocity(0.5))
position: Position = robot.get(POSITION)
velocity: Velocity = robot.get(VELOCITY)
removed: Position = robot.unregister(POSITION)
