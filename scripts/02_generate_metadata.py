#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
02_generate_metadata.py

Genera automáticamente metadata.csv a partir de los archivos WAV
"""

from pathlib import Path
import pandas as pd


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "vowels"
OUTPUT_CSV = BASE_DIR / "data" / "metadata.csv"


def parse_filename(filename):
    stem = Path(filename).stem
    parts = stem.split("_")

    if len(parts) < 3:
        return None, None

    vowel = parts[1]
    student = "_".join(parts[2:])

    return vowel, student


def main():
    print("Generando metadata...")

    wav_files = sorted(DATA_DIR.glob("*.wav"))

    rows = []

    for wav_path in wav_files:
        vowel, student = parse_filename(wav_path.name)

        rows.append({
            "filename": wav_path.name,
            "student": student,
            "vowel": vowel,
            "gender": ""  # <-- lo completas tú después
        })

    df = pd.DataFrame(rows)
    df.to_csv(OUTPUT_CSV, index=False)

    print(f"Metadata creada en: {OUTPUT_CSV}")
    print(df)


if __name__ == "__main__":
    main()