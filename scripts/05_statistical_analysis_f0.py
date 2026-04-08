#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
05_statistical_analysis_f0.py

Realiza:
- Boxplot de f0 por género
- Histograma de f0
- Test estadístico (t-test de Welch)

Usa:
- results/results_f0.csv
- data/metadata.csv
"""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import ttest_ind

# Rutas

BASE_DIR = Path(__file__).resolve().parent.parent
RESULTS_CSV = BASE_DIR / "results" / "results_f0.csv"
METADATA_CSV = BASE_DIR / "data" / "metadata.csv"
PLOT_DIR = BASE_DIR / "results" / "plots"


def normalize_gender(value):
    """
    Normaliza valores de género para aceptar español o inglés.
    """
    if pd.isna(value):
        return None

    value = str(value).strip().lower()

    mapping = {
        "hombre": "male",
        "mujer": "female",
        "male": "male",
        "female": "female",
    }

    return mapping.get(value, None)


def main():
    print("Cargando datos...")

    if not RESULTS_CSV.exists():
        raise FileNotFoundError(f"No existe el archivo: {RESULTS_CSV}")

    if not METADATA_CSV.exists():
        raise FileNotFoundError(f"No existe el archivo: {METADATA_CSV}")

    df_f0 = pd.read_csv(RESULTS_CSV)
    df_meta = pd.read_csv(METADATA_CSV)

    # Verificación básica de columnas
    required_f0_cols = {"filename", "f0_hz"}
    required_meta_cols = {"filename", "student", "vowel", "gender"}

    missing_f0 = required_f0_cols - set(df_f0.columns)
    missing_meta = required_meta_cols - set(df_meta.columns)

    if missing_f0:
        raise ValueError(f"Faltan columnas en results_f0.csv: {missing_f0}")

    if missing_meta:
        raise ValueError(f"Faltan columnas en metadata.csv: {missing_meta}")

    # Merge
    df = pd.merge(df_f0, df_meta, on="filename", how="left")

    # Limpieza de columnas duplicadas
    if "student_x" in df.columns and "student_y" in df.columns:
        df["student"] = df["student_y"].fillna(df["student_x"])
        df = df.drop(columns=["student_x", "student_y"])

    if "vowel_x" in df.columns and "vowel_y" in df.columns:
        df["vowel"] = df["vowel_y"].fillna(df["vowel_x"])
        df = df.drop(columns=["vowel_x", "vowel_y"])

    # Normalizar género
    df["gender"] = df["gender"].apply(normalize_gender)

    print("\nVista previa después del merge:")
    print(df[["filename", "student", "vowel", "gender", "f0_hz"]])

    # Avisar si hay géneros no reconocidos
    unknown_gender = df[df["gender"].isna()]
    if not unknown_gender.empty:
        print("\nAdvertencia: hay filas con género no reconocido o vacío:")
        print(unknown_gender[["filename", "student", "gender"]])

    # Separar grupos
    male = df[df["gender"] == "male"]["f0_hz"].dropna()
    female = df[df["gender"] == "female"]["f0_hz"].dropna()

    print("\nValores hombres:", male.values)
    print("Valores mujeres:", female.values)

    print("\nResumen por grupo:")
    print(f"Hombres -> n = {len(male)}, media = {male.mean():.2f} Hz, mediana = {male.median():.2f} Hz")
    print(f"Mujeres -> n = {len(female)}, media = {female.mean():.2f} Hz, mediana = {female.median():.2f} Hz")

    if len(male) == 0 or len(female) == 0:
        raise ValueError(
            "Uno de los grupos quedó vacío. Revisa la columna 'gender' en metadata.csv."
        )

    # Crear carpeta de salida
    PLOT_DIR.mkdir(parents=True, exist_ok=True)

    # BOXPLOT
    
    plt.figure(figsize=(8, 5))
    plt.boxplot([male, female], tick_labels=["Hombres", "Mujeres"])
    plt.ylabel("Frecuencia fundamental (Hz)")
    plt.title("Distribución de f0 por género")
    plt.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.savefig(PLOT_DIR / "boxplot_f0.png", dpi=150, bbox_inches="tight")
    plt.show()

   
    # HISTOGRAMA
    
    plt.figure(figsize=(8, 5))
    plt.hist(male, alpha=0.7, label="Hombres")
    plt.hist(female, alpha=0.7, label="Mujeres")
    plt.xlabel("Frecuencia fundamental (Hz)")
    plt.ylabel("Cantidad")
    plt.title("Histograma de f0")
    plt.legend()
    plt.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.savefig(PLOT_DIR / "histogram_f0.png", dpi=150, bbox_inches="tight")
    plt.show()

    # TEST ESTADÍSTICO
    # equal_var=False -> t-test de Welch
    t_stat, p_value = ttest_ind(male, female, equal_var=False)

    print("\n=========================")
    print("RESULTADO TEST t (Welch)")
    print("=========================")
    print(f"t-statistic: {t_stat:.4f}")
    print(f"p-value: {p_value:.6f}")

    if p_value < 0.05:
        print("Conclusión: diferencia estadísticamente significativa entre grupos.")
    else:
        print("Conclusión: no hay evidencia suficiente de diferencia entre grupos.")


if __name__ == "__main__":
    main()