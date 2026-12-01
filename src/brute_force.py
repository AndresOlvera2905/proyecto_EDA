from itertools import combinations
from typing import List, Optional
from src.models import Point, Circle


def circle_from_two_points(a: Point, b: Point) -> Circle:
    center = Point((a.x + b.x) / 2.0, (a.y + b.y) / 2.0)
    radius = a.distance_to(b) / 2.0
    return Circle(center, radius)


def circle_from_three_points(a: Point, b: Point, c: Point) -> Optional[Circle]:
    # Determinante para verificar si los puntos son colineales
    d = 2 * (a.x * (b.y - c.y) + b.x * (c.y - a.y) + c.x * (a.y - b.y))
    if abs(d) < 1e-12:
        return None

    ux = (
        (a.x**2 + a.y**2) * (b.y - c.y)
        + (b.x**2 + b.y**2) * (c.y - a.y)
        + (c.x**2 + c.y**2) * (a.y - b.y)
    ) / d
    uy = (
        (a.x**2 + a.y**2) * (c.x - b.x)
        + (b.x**2 + b.y**2) * (a.x - c.x)
        + (c.x**2 + c.y**2) * (b.x - a.x)
    ) / d

    center = Point(ux, uy)
    return Circle(center, center.distance_to(a))


def smallest_enclosing_disc_brute_force(points: List[Point]) -> Circle:
    n = len(points)
    if n == 0:
        return Circle(Point(0.0, 0.0), 0.0)
    if n == 1:
        return Circle(points[0], 0.0)

    best_circle = Circle(Point(0.0, 0.0), float("inf"))

    # 1. Probar todos los pares de puntos como diámetro: O(n^3)
    for a, b in combinations(points, 2):
        candidate = circle_from_two_points(a, b)
        if candidate.radius < best_circle.radius:
            if all(candidate.contains(p) for p in points):
                best_circle = candidate

    # 2. Probar todos los tríos de puntos como círculo circunscrito: O(n^4)
    for a, b, c in combinations(points, 3):
        candidate = circle_from_three_points(a, b, c)
        if candidate and candidate.radius < best_circle.radius:
            if all(candidate.contains(p) for p in points):
                best_circle = candidate

    return best_circle