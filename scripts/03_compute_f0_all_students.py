#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
03_compute_f0_all_students.py

Lee todos los archivos WAV en data/vowels/,
estima la frecuencia fundamental (f0) de cada archivo
y guarda los resultados en results/results_f0.csv

Requiere:
    pip install numpy pandas librosa soundfile
"""

from pathlib import Path
import numpy as np
import pandas as pd
import librosa

# Configuración de rutas

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "vowels"
RESULTS_DIR = BASE_DIR / "results"
OUTPUT_CSV = RESULTS_DIR / "results_f0.csv"

# Funciones auxiliares

def parse_filename(filename: str):
    """
    Espera nombres del tipo:
        vocal_a_jose_vera.wav
        vocal_e_dafne.wav

    Retorna:
        vowel, student
    """
    stem = Path(filename).stem
    parts = stem.split("_")

    if len(parts) < 3 or parts[0] != "vocal":
        return None, None

    vowel = parts[1]
    student = "_".join(parts[2:])
    return vowel, student


def estimate_f0_yin(y, sr, fmin=70, fmax=400):
    """
    Estima f0 usando librosa.yin.
    Retorna la mediana de los valores válidos.
    """
    try:
        f0 = librosa.yin(
            y,
            fmin=fmin,
            fmax=fmax,
            sr=sr
        )

        f0_valid = f0[np.isfinite(f0)]
        if len(f0_valid) == 0:
            return np.nan

        return float(np.median(f0_valid))

    except Exception:
        return np.nan

# Programa principal

def main():
    print("Buscando archivos WAV en:", DATA_DIR)

    if not DATA_DIR.exists():
        raise FileNotFoundError(f"No existe la carpeta: {DATA_DIR}")

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    wav_files = sorted(DATA_DIR.glob("*.wav"))

    if len(wav_files) == 0:
        print("No se encontraron archivos .wav")
        return

    rows = []

    for wav_path in wav_files:
        print(f"Procesando: {wav_path.name}")

        vowel, student = parse_filename(wav_path.name)

        try:
            y, sr = librosa.load(wav_path, sr=None, mono=True)
            duration_sec = len(y) / sr if sr > 0 else np.nan

            # quitar DC y normalizar suavemente
            y = y - np.mean(y)
            max_abs = np.max(np.abs(y))
            if max_abs > 0:
                y = y / max_abs

            f0_hz = estimate_f0_yin(y, sr)

            rows.append({
                "filename": wav_path.name,
                "student": student,
                "vowel": vowel,
                "sample_rate_hz": sr,
                "duration_sec": round(duration_sec, 3),
                "f0_hz": round(f0_hz, 2) if np.isfinite(f0_hz) else np.nan
            })

        except Exception as e:
            rows.append({
                "filename": wav_path.name,
                "student": student,
                "vowel": vowel,
                "sample_rate_hz": np.nan,
                "duration_sec": np.nan,
                "f0_hz": np.nan
            })
            print(f"  Error en {wav_path.name}: {e}")

    df = pd.DataFrame(rows)
    df.to_csv(OUTPUT_CSV, index=False)

    print("\nProceso terminado.")
    print(f"Resultados guardados en: {OUTPUT_CSV}")
    print("\nResumen:")
    print(df)


if __name__ == "__main__":
    main()