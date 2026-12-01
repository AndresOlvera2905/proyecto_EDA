import random
import sys
from typing import List
from src.models import Point, Circle
from src.brute_force import circle_from_two_points, circle_from_three_points

# Aumentar el límite de recursión para instancias grandes en pruebas de rendimiento
sys.setrecursionlimit(20000)


def _trivial_circle(boundary: List[Point]) -> Circle:
    if not boundary:
        return Circle(Point(0.0, 0.0), 0.0)
    if len(boundary) == 1:
        return Circle(boundary[0], 0.0)
    if len(boundary) == 2:
        return circle_from_two_points(boundary[0], boundary[1])

    c = circle_from_three_points(boundary[0], boundary[1], boundary[2])
    # Respaldo si los 3 puntos en frontera son colineales
    if c is None:
        pairs = [
            circle_from_two_points(boundary[0], boundary[1]),
            circle_from_two_points(boundary[1], boundary[2]),
            circle_from_two_points(boundary[0], boundary[2]),
        ]
        return max(pairs, key=lambda circ: circ.radius)
    return c


def _welzl_recursive(points: List[Point], boundary: List[Point], n: int) -> Circle:
    if n == 0 or len(boundary) == 3:
        return _trivial_circle(boundary)

    p = points[n - 1]
    disc = _welzl_recursive(points, boundary, n - 1)

    if disc.contains(p):
        return disc

    return _welzl_recursive(points, boundary + [p], n - 1)


def smallest_enclosing_disc_optimal(points: List[Point], seed: int = 42) -> Circle:
    shuffled = list(points)
    rng = random.Random(seed)
    rng.shuffle(shuffled)
    return _welzl_recursive(shuffled, [], len(shuffled))