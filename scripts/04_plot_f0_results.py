#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
04_plot_f0_results.py

Grafica la frecuencia fundamental (f0) por estudiante
y colorea por género.
"""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

# Rutas

BASE_DIR = Path(__file__).resolve().parent.parent
CSV_PATH = BASE_DIR / "results" / "results_f0.csv"
PLOT_DIR = BASE_DIR / "results" / "plots"
PLOT_PATH = PLOT_DIR / "f0_by_student_colored.png"

# Definir género manualmente

GENDER_MAP = {
    "antonella": "female",
    "antonia": "female",
    "dafne": "female",
    # agrega más si es necesario
}


def get_color(student):
    if GENDER_MAP.get(student, "male") == "female":
        return "red"
    else:
        return "blue"


def main():
    print("Cargando datos...")

    df = pd.read_csv(CSV_PATH)

    # Ordenar por frecuencia
    df = df.sort_values("f0_hz")

    # Colores
    colors = [get_color(s) for s in df["student"]]

    # =========================
    # Gráfico
    # =========================
    plt.figure(figsize=(10, 5))
    plt.bar(df["student"], df["f0_hz"], color=colors)

    plt.xticks(rotation=45)
    plt.ylabel("Frecuencia fundamental (Hz)")
    plt.xlabel("Estudiante")
    plt.title("Frecuencia fundamental por estudiante")

    # Leyenda manual
    plt.scatter([], [], color="red", label="Voz femenina")
    plt.scatter([], [], color="blue", label="Voz masculina")
    plt.legend()

    plt.tight_layout()

    # Guardar
    PLOT_DIR.mkdir(parents=True, exist_ok=True)
    plt.savefig(PLOT_PATH, dpi=150)

    print(f"Gráfico guardado en: {PLOT_PATH}")
    plt.grid()
    plt.show()


if __name__ == "__main__":
    main()