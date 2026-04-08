#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
06_simple_classifier.py

Clasificador simple basado en frecuencia fundamental (f0).
Regla:
    si f0 > THRESHOLD -> female
    si f0 <= THRESHOLD -> male
"""

from pathlib import Path
import pandas as pd

# Configuración

THRESHOLD = 150  # Hz

BASE_DIR = Path(__file__).resolve().parent.parent
RESULTS_CSV = BASE_DIR / "results" / "results_f0.csv"
METADATA_CSV = BASE_DIR / "data" / "metadata.csv"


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


def predict_gender(f0):
    if pd.isna(f0):
        return None
    return "female" if f0 > THRESHOLD else "male"


def main():
    print("Cargando datos...")

    if not RESULTS_CSV.exists():
        raise FileNotFoundError(f"No existe: {RESULTS_CSV}")

    if not METADATA_CSV.exists():
        raise FileNotFoundError(f"No existe: {METADATA_CSV}")

    df_f0 = pd.read_csv(RESULTS_CSV)
    df_meta = pd.read_csv(METADATA_CSV)

    df = pd.merge(df_f0, df_meta, on="filename", how="left")

    # Resolver columnas duplicadas después del merge
    if "student_x" in df.columns and "student_y" in df.columns:
        df["student"] = df["student_y"].fillna(df["student_x"])
        df.drop(columns=["student_x", "student_y"], inplace=True)

    if "vowel_x" in df.columns and "vowel_y" in df.columns:
        df["vowel"] = df["vowel_y"].fillna(df["vowel_x"])
        df.drop(columns=["vowel_x", "vowel_y"], inplace=True)

    # Normalizar género real
    df["gender"] = df["gender"].apply(normalize_gender)

    # Predicción
    df["predicted_gender"] = df["f0_hz"].apply(predict_gender)

    print("\nVista previa:")
    print(df.columns.tolist())
    print(df.head())

    # Evaluación
    valid_df = df.dropna(subset=["gender", "predicted_gender"]).copy()

    correct = (valid_df["gender"] == valid_df["predicted_gender"]).sum()
    total = len(valid_df)
    accuracy = correct / total if total > 0 else 0.0

    print("\nResultados:")
    print(valid_df[["student", "f0_hz", "gender", "predicted_gender"]])

    print("\n=========================")
    print("EVALUACIÓN")
    print("=========================")
    print(f"Umbral usado: {THRESHOLD} Hz")
    print(f"Correctos: {correct}/{total}")
    print(f"Accuracy: {accuracy:.2%}")

    errors = valid_df[valid_df["gender"] != valid_df["predicted_gender"]]

    if not errors.empty:
        print("\nErrores de clasificación:")
        print(errors[["student", "f0_hz", "gender", "predicted_gender"]])
    else:
        print("\nClasificación perfecta")


if __name__ == "__main__":
    main()