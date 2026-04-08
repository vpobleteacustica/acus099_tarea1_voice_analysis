#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
07_find_best_threshold.py

Prueba múltiples umbrales para clasificar género a partir de f0
y encuentra el umbral con mejor accuracy.
"""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt



# Rutas

BASE_DIR = Path(__file__).resolve().parent.parent
RESULTS_CSV = BASE_DIR / "results" / "results_f0.csv"
METADATA_CSV = BASE_DIR / "data" / "metadata.csv"
PLOT_DIR = BASE_DIR / "results" / "plots"
OUTPUT_CSV = BASE_DIR / "results" / "threshold_search_results.csv"


def normalize_gender(value):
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


def predict_gender(f0, threshold):
    if pd.isna(f0):
        return None
    return "female" if f0 > threshold else "male"


def compute_accuracy(df, threshold):
    df_temp = df.copy()
    df_temp["predicted_gender"] = df_temp["f0_hz"].apply(lambda x: predict_gender(x, threshold))

    valid_df = df_temp.dropna(subset=["gender", "predicted_gender"])

    correct = (valid_df["gender"] == valid_df["predicted_gender"]).sum()
    total = len(valid_df)

    accuracy = correct / total if total > 0 else 0.0
    return accuracy, correct, total


def main():
    print("Cargando datos...")

    df_f0 = pd.read_csv(RESULTS_CSV)
    df_meta = pd.read_csv(METADATA_CSV)

    df = pd.merge(df_f0, df_meta, on="filename", how="left")

    # Resolver columnas duplicadas
    if "student_x" in df.columns and "student_y" in df.columns:
        df["student"] = df["student_y"].fillna(df["student_x"])
        df.drop(columns=["student_x", "student_y"], inplace=True)

    if "vowel_x" in df.columns and "vowel_y" in df.columns:
        df["vowel"] = df["vowel_y"].fillna(df["vowel_x"])
        df.drop(columns=["vowel_x", "vowel_y"], inplace=True)

    # Normalizar género
    df["gender"] = df["gender"].apply(normalize_gender)

    # Rango de umbrales a probar
    thresholds = range(80, 281, 5)

    rows = []

    for threshold in thresholds:
        accuracy, correct, total = compute_accuracy(df, threshold)
        rows.append({
            "threshold_hz": threshold,
            "accuracy": accuracy,
            "correct": correct,
            "total": total
        })

    results_df = pd.DataFrame(rows)

    # Encontrar mejor umbral
    best_row = results_df.loc[results_df["accuracy"].idxmax()]
    best_threshold = best_row["threshold_hz"]
    best_accuracy = best_row["accuracy"]

    print("\nResultados de búsqueda:")
    print(results_df)

    print("\n=========================")
    print("MEJOR UMBRAL")
    print("=========================")
    print(f"Best threshold: {best_threshold} Hz")
    print(f"Best accuracy : {best_accuracy:.2%}")

    # Guardar CSV
    PLOT_DIR.mkdir(parents=True, exist_ok=True)
    results_df.to_csv(OUTPUT_CSV, index=False)
    print(f"\nResultados guardados en: {OUTPUT_CSV}")

    # Gráfico
    plt.figure(figsize=(8, 5))
    plt.plot(results_df["threshold_hz"], results_df["accuracy"], marker="o")
    plt.xlabel("Threshold (Hz)")
    plt.ylabel("Accuracy")
    plt.title("Accuracy vs Threshold")
    plt.grid(alpha=0.3)

    # marcar el mejor
    plt.axvline(best_threshold, linestyle="--", alpha=0.7)
    plt.text(best_threshold, best_accuracy, f"  Best = {best_threshold} Hz", va="bottom")

    plt.tight_layout()
    plt.savefig(PLOT_DIR / "accuracy_vs_threshold.png", dpi=150, bbox_inches="tight")
    plt.show()


if __name__ == "__main__":
    main()