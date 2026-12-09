"""EDO separable y'=-2y, y(0)=1: Euler en [0,1] con h=0.2.

No requiere dependencias externas. Uso: python euler.py [--csv resultados.csv]
"""
import argparse
import csv
import math
from pathlib import Path

H = 0.2
N_PASOS = 5
Y_INICIAL = 1.0


def f(t, y):
    """Pendiente de la EDO; t permite conservar la interfaz f(t,y)."""
    return -2.0 * y


def exacta(t):
    return math.exp(-2.0 * t)


def euler():
    """Devuelve filas (n,t,y_euler,y_exacta,error_absoluto)."""
    y = Y_INICIAL
    filas = []
    for n in range(N_PASOS + 1):
        t = n * H  # Evita la acumulación repetida t += H.
        referencia = exacta(t)
        filas.append((n, t, y, referencia, abs(y - referencia)))
        if n < N_PASOS:
            y += H * f(t, y)
    return filas


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, help="Ruta opcional para guardar la tabla CSV")
    args = parser.parse_args()
    filas = euler()
    assert len(filas) == 6
    assert filas[0][1] == 0.0 and filas[-1][1] == 1.0
    assert all(math.isfinite(valor) for fila in filas for valor in fila)
    for n, t, y, referencia, error in filas:
        assert math.isclose(y, 0.6**n, rel_tol=1e-12, abs_tol=1e-12)
    assert math.isclose(filas[-1][2], 0.07776, rel_tol=1e-12)

    print("EDO: y'=-2y, y(0)=1; intervalo [0,1], h=0.2")
    print("5 pasos y 6 puntos, incluido el inicial")
    print(f"{'n':>2} {'t':>5} {'Euler':>13} {'Exacta':>13} {'Error absoluto':>16}")
    for n, t, y, referencia, error in filas:
        print(f"{n:2d} {t:5.1f} {y:13.9f} {referencia:13.9f} {error:16.9f}")
    print(f"Error absoluto final: {filas[-1][4]:.12f}")
    print(f"Error absoluto maximo: {max(fila[4] for fila in filas):.12f}")
    print("Comprobaciones de puntos, intervalo y recurrencia: correctas.")

    if args.csv:
        with args.csv.open("w", newline="", encoding="utf-8") as archivo:
            writer = csv.writer(archivo)
            writer.writerow(["n", "t", "y_euler", "y_exacta", "error_absoluto"])
            writer.writerows(filas)
        print(f"CSV guardado: {args.csv}")


if __name__ == "__main__":
    main()
