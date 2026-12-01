# proyecto_EDA# Círculo Mínimo Envolvente (Smallest Enclosing Disc)

Proyecto de Estructura de Datos y Algoritmos basado en el **Capítulo 4 (Sección 4.7)** del libro *Computational Geometry: Algorithms and Applications* (de Berg et al.)[cite: 3].

## Requisitos del Sistema
* **Lenguaje:** Python 3.10 o superior[cite: 6, 7].
* **Dependencias externas:** Ninguna (utiliza únicamente la biblioteca estándar de Python).

## Estructura del Proyecto
```text
proyecto-sed/
├── README.md
├── demo.py               # Ejecución completa para presentación en vivo
├── benchmark.py          # Comparativa detallada de tiempos de ejecución
├── src/
│   ├── __init__.py       # Inicializador del paquete
│   ├── models.py         # Clases base: Point y Circle
│   ├── brute_force.py    # Solución exacta por fuerza bruta O(n^4)
│   └── optimal.py        # Algoritmo incremental aleatorizado de Welzl O(n)
└── tests/
    └── test_disc.py      # Pruebas unitarias y casos borde