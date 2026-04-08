#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
02_waveform_slicing.py

Muestra la señal completa y una ventana corta
para observar la periodicidad de una vocal.
"""

import numpy as np
import matplotlib.pyplot as plt
import librosa
from pathlib import Path


# =========================
# CONFIGURACIÓN
# =========================
AUDIO_PATH = "data/vowels/vocal_a_jose_vera.wav"   # cambia por tu archivo
SAVE_FIGURES = True

# Ventana a observar (en segundos)
WINDOW_START = 0.50      # inicio de la ventana
WINDOW_DURATION = 0.03   # duración de la ventana (30 ms) cambiar a 0.01, 0.02, 0.05 y observar


# =========================
# Rutas
# =========================
BASE_DIR = Path(__file__).resolve().parent.parent
PLOT_DIR = BASE_DIR / "results" / "plots"
PLOT_DIR.mkdir(parents=True, exist_ok=True)

filename = Path(AUDIO_PATH).stem


def main():
    # =========================
    # 1. Cargar audio
    # =========================
    y, sr = librosa.load(AUDIO_PATH, sr=None)

    duration = len(y) / sr
    t = np.arange(len(y)) / sr

    print(f"Archivo: {AUDIO_PATH}")
    print(f"Sampling rate: {sr} Hz")
    print(f"Duración: {duration:.3f} s")

    # =========================
    # 2. Señal completa
    # =========================
    plt.figure(figsize=(10, 4))
    plt.plot(t, y)
    plt.title("Señal completa en el tiempo")
    plt.xlabel("Tiempo (s)")
    plt.ylabel("Amplitud")
    plt.axvspan(
        WINDOW_START,
        WINDOW_START + WINDOW_DURATION,
        alpha=0.3,
        label="Ventana observada"
    )
    plt.legend()
    plt.tight_layout()

    if SAVE_FIGURES:
        plt.savefig(PLOT_DIR / f"{filename}_full_waveform.png", dpi=150, bbox_inches="tight")

    plt.show()

    # =========================
    # 3. Extraer ventana
    # =========================
    start_sample = int(WINDOW_START * sr)
    end_sample = int((WINDOW_START + WINDOW_DURATION) * sr)

    y_window = y[start_sample:end_sample]
    t_window = np.arange(len(y_window)) / sr

    print(f"Ventana: desde {WINDOW_START:.3f} s hasta {WINDOW_START + WINDOW_DURATION:.3f} s")
    print(f"Muestras en la ventana: {len(y_window)}")

    # =========================
    # 4. Graficar ventana ampliada
    # =========================
    plt.figure(figsize=(10, 4))
    plt.plot(t_window, y_window)
    plt.title("Ventana ampliada de la señal")
    plt.xlabel("Tiempo dentro de la ventana (s)")
    plt.ylabel("Amplitud")
    plt.tight_layout()

    if SAVE_FIGURES:
        plt.savefig(PLOT_DIR / f"{filename}_windowed_waveform.png", dpi=150, bbox_inches="tight")

    plt.show()


if __name__ == "__main__":
    main()