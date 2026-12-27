from __future__ import annotations

import math
import random
from dataclasses import dataclass


def _finite(**values):
    for name, value in values.items():
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
            raise ValueError(f"{name} must be a finite number")


@dataclass(frozen=True)
class Dimension:
    """One part dimension. direction is +1 if it opens the gap, -1 if it closes it."""
    name: str
    nominal: float
    tolerance: float  # plus or minus this much
    direction: int = 1

    def __post_init__(self):
        _finite(nominal=self.nominal, tolerance=self.tolerance)
        if self.tolerance < 0:
            raise ValueError("tolerance must be zero or more")
        if self.direction not in (1, -1):
            raise ValueError("direction must be 1 or -1")


def _nominal(stack):
    if not stack:
        raise ValueError("the stack needs at least one dimension")
    return math.fsum(d.nominal * d.direction for d in stack)


def worst_case(stack) -> tuple[float, float]:
    """Smallest and largest gap if every part sits at its worst limit together."""
    middle, spread = _nominal(stack), math.fsum(d.tolerance for d in stack)
    return middle - spread, middle + spread


def statistical(stack) -> tuple[float, float]:
    """Root-sum-square range.

    Assumes independent, centred, normally distributed parts whose tolerance is
    three standard deviations. Small batches often break those assumptions.
    """
    middle, spread = _nominal(stack), math.sqrt(math.fsum(d.tolerance ** 2 for d in stack))
    return middle - spread, middle + spread


def simulate(stack, low, high, shape="uniform", runs=36000, seed=36) -> float:
    """Share of simulated assemblies whose gap falls outside low..high."""
    _finite(low=low, high=high)
    if low > high:
        raise ValueError("low must not be above high")
    if type(runs) is not int or runs < 1:
        raise ValueError("runs must be a whole number of 1 or more")
    if shape not in ("uniform", "normal"):
        raise ValueError("shape must be 'uniform' or 'normal'")
    middle, rng, outside = _nominal(stack), random.Random(seed), 0
    for _ in range(runs):
        gap = middle
        for d in stack:
            gap += rng.uniform(-d.tolerance, d.tolerance) if shape == "uniform" else rng.gauss(0, d.tolerance / 3)
        outside += not low <= gap <= high
    return outside / runs


def conformance(measured, low, high, uncertainty) -> str:
    """'conforms', 'does not conform' or 'cannot tell'.

    uncertainty is the expanded uncertainty: the plus-or-minus figure on a
    calibration certificate. A result closer to a limit than that figure is
    reported as 'cannot tell' instead of being rounded into a pass.
    """
    _finite(measured=measured, low=low, high=high, uncertainty=uncertainty)
    if low > high or uncertainty < 0:
        raise ValueError("low must not be above high, and uncertainty must be zero or more")
    if low + uncertainty <= measured <= high - uncertainty:
        return "conforms"
    if measured < low - uncertainty or measured > high + uncertainty:
        return "does not conform"
    return "cannot tell"
