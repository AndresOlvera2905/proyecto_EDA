import random
import time
from typing import List
from src.models import Point
from src.brute_force import smallest_enclosing_disc_brute_force
from src.optimal import smallest_enclosing_disc_optimal


def generate_random_points(n: int, seed: int = 42) -> List[Point]:
    rng = random.Random(seed)
    return [Point(rng.uniform(-1000.0, 1000.0), rng.uniform(-1000.0, 1000.0)) for _ in range(n)]


def run_benchmark():
    print("=== BENCHMARK: CÍRCULO MÍNIMO ENVOLVENTE (CAP. 4.7) ===\n")
    print(f"{'N (Puntos)':<12} | {'Fuerza Bruta O(n^4)':<22} | {'Óptimo Welzl O(n)':<22} | {'¿Coinciden?'}")
    print("-" * 78)

    sizes_comparison = [10, 30, 60, 100, 150]
    for n in sizes_comparison:
        pts = generate_random_points(n)

        t0 = time.perf_counter()
        res_bf = smallest_enclosing_disc_brute_force(pts)
        time_bf = time.perf_counter() - t0

        t0 = time.perf_counter()
        res_opt = smallest_enclosing_disc_optimal(pts)
        time_opt = time.perf_counter() - t0

        match = abs(res_bf.radius - res_opt.radius) < 1e-5
        print(f"{n:<12} | {time_bf:>18.6f} s | {time_opt:>18.6f} s | {'Sí' if match else 'No'}")

    print("\n=== ESCALABILIDAD SOLO ALGORITMO ÓPTIMO (WELZL) ===\n")
    print(f"{'N (Puntos)':<12} | {'Óptimo Welzl O(n)':<22} | {'Radio calculado'}")
    print("-" * 58)

    sizes_large = [500, 1000, 5000, 10000]
    for n in sizes_large:
        pts = generate_random_points(n)
        t0 = time.perf_counter()
        res_opt = smallest_enclosing_disc_optimal(pts)
        time_opt = time.perf_counter() - t0
        print(f"{n:<12} | {time_opt:>18.6f} s | {res_opt.radius:>14.4f}")


if __name__ == "__main__":
    run_benchmark()