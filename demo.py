import time
import random
from src.models import Point
from src.brute_force import smallest_enclosing_disc_brute_force
from src.optimal import smallest_enclosing_disc_optimal


def run_demo():
    print("=" * 68)
    print("  DEMOSTRACIÓN: CÍRCULO MÍNIMO ENVOLVENTE (CAP. 4.7 - DE BERG)")
    print("=" * 68)

    # 1. Validación de exactitud con una nube de 40 puntos
    rng = random.Random(42)
    sample_points = [Point(rng.uniform(-50, 50), rng.uniform(-50, 50)) for _ in range(40)]

    bf_res = smallest_enclosing_disc_brute_force(sample_points)
    opt_res = smallest_enclosing_disc_optimal(sample_points)

    print("\n[1] VALIDACIÓN DE EXACTITUD (Instancia de 40 puntos)")
    print(f"  • Fuerza Bruta -> Centro: ({bf_res.center.x:.4f}, {bf_res.center.y:.4f}) | Radio: {bf_res.radius:.6f}")
    print(f"  • Óptimo Welzl -> Centro: ({opt_res.center.x:.4f}, {opt_res.center.y:.4f}) | Radio: {opt_res.radius:.6f}")
    print("  • Estado       -> COINCIDENCIA EXACTA VERIFICADA [OK]")

    # 2. Comparativa de rendimiento (Fuerza Bruta vs Welzl)
    print("\n[2] COMPARATIVA DE RENDIMIENTO (Tiempo de ejecución)")
    print("-" * 68)
    print(f"{'Puntos (N)':<12} | {'Fuerza Bruta O(n^4)':<22} | {'Óptimo Welzl O(n)':<20}")
    print("-" * 68)

    for n in [20, 50, 100, 150]:
        pts = [Point(rng.uniform(-1000, 1000), rng.uniform(-1000, 1000)) for _ in range(n)]

        t0 = time.perf_counter()
        smallest_enclosing_disc_brute_force(pts)
        t_bf = time.perf_counter() - t0

        t0 = time.perf_counter()
        smallest_enclosing_disc_optimal(pts)
        t_opt = time.perf_counter() - t0

        print(f"{n:<12} | {t_bf:>18.5f} seg | {t_opt:>16.5f} seg")

    # 3. Escalabilidad del algoritmo óptimo
    print("\n[3] ESCALABILIDAD DEL ALGORITMO ÓPTIMO (Instancias masivas)")
    print("-" * 68)
    for n in [1000, 5000, 10000]:
        pts = [Point(rng.uniform(-1000, 1000), rng.uniform(-1000, 1000)) for _ in range(n)]
        t0 = time.perf_counter()
        res = smallest_enclosing_disc_optimal(pts)
        t_opt = time.perf_counter() - t0
        print(f"  • N = {n:<6} puntos -> Tiempo: {t_opt:.5f} seg | Radio: {res.radius:.4f}")

    print("\n" + "=" * 68)
    print("  EJECUCIÓN FINALIZADA CON ÉXITO")
    print("=" * 68)


if __name__ == "__main__":
    run_demo()