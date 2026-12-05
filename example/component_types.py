"""Define shared component types once; import these instances in application code."""

from typing import Final

from models import JointState, Position, Velocity

from robot_registry import ComponentType

POSITION: Final[ComponentType[Position]] = ComponentType(Position)
VELOCITY: Final[ComponentType[Velocity]] = ComponentType(Velocity)
JOINT_STATE: Final[ComponentType[JointState]] = ComponentType(JointState)
