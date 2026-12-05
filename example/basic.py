"""Typed registration, retrieval, explicit updates, and runtime extension."""

from typing import Final

from component_types import JOINT_STATE, POSITION, VELOCITY
from models import Battery, JointState, Position, Velocity

from robot_registry import ComponentRegistry, ComponentType


def add_battery_plugin(robot: ComponentRegistry) -> ComponentType[Battery]:
    # A new component type can be created and registered at runtime,
    # without changing ComponentRegistry.
    battery: Final[ComponentType[Battery]] = ComponentType(Battery)
    robot.reg(battery, Battery(voltage=24.0, percentage=85.0))
    return battery


def main() -> None:
    robot = ComponentRegistry()
    robot.reg(POSITION, Position(1.0, 2.0, 3.0))
    robot.reg(VELOCITY, Velocity(0.1, 0.0, 0.0))
    robot.reg(JOINT_STATE, JointState(("shoulder", "elbow"), (0.2, 0.5)))

    position = robot.get(POSITION)  # Inferred as Position, with x/y/z completion.
    print("name:", POSITION.name)
    print("Position:", position)
    print("Position.x:", position.x)
    print("Velocity:", robot.get(VELOCITY))
    print("Joints:", robot.get(JOINT_STATE))

    robot.reg(POSITION, Position(4.0, 5.0, 6.0), replace=True)
    print("Updated position:", robot.get(POSITION))

    battery = add_battery_plugin(robot)
    print("Plugin battery:", robot.get(battery))  # Inferred as Battery.
    print("Registered entries:", len(robot))
    print("Battery remains:", robot.has(battery))

    # The following would fail static checking and raise TypeError at runtime:
    # robot.reg(POSITION, Velocity(0.0, 0.0, 0.0))


if __name__ == "__main__":
    main()
