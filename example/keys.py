"""Define shared keys once; import these instances in application code."""

from typing import Final

from models import JointState, Position, Velocity

from robot_registry import ComponentKey

POSITION: Final[ComponentKey[Position]] = ComponentKey("position", Position)
VELOCITY: Final[ComponentKey[Velocity]] = ComponentKey("velocity", Velocity)
JOINT_STATE: Final[ComponentKey[JointState]] = ComponentKey("joint_state", JointState)
