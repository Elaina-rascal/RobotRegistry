"""Business data classes belong to the application, not the framework."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Position:
    x: float
    y: float
    z: float


@dataclass(frozen=True)
class Velocity:
    x: float
    y: float
    z: float


@dataclass(frozen=True)
class JointState:
    names: tuple[str, ...]
    positions: tuple[float, ...]


@dataclass(frozen=True)
class Battery:
    voltage: float
    percentage: float
