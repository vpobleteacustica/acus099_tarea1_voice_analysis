#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
03_period_from_peaks.py

Estima el período T y la frecuencia fundamental f0
a partir de los picos de una ventana de la señal.
"""

import numpy as np
import matplotlib.pyplot as plt
import librosa
from scipy.signal import find_peaks
from pathlib import Path

# CONFIGURACIÓN
AUDIO_PATH = "data/vowels/vocal_a_jose_vera.wav"   # cambiar por el archivo del estudiante
SAVE_FIGURES = True

# Ventana a observar
WINDOW_START = 0.50       # segundos
WINDOW_DURATION = 0.05    # segundos

# Parámetros para detectar peaks
MIN_PEAK_DISTANCE_SEC = 0.007   # distancia mínima entre peaks (4 ms aprox)
MIN_PEAK_HEIGHT = 0.02          # altura mínima del peak

# Rutas
BASE_DIR = Path(__file__).resolve().parent.parent
PLOT_DIR = BASE_DIR / "results" / "plots"
PLOT_DIR.mkdir(parents=True, exist_ok=True)

filename = Path(AUDIO_PATH).stem


def main():
    
    # 1. Cargar audio
    y, sr = librosa.load(AUDIO_PATH, sr=None)

    print(f"Archivo: {AUDIO_PATH}")
    print(f"Sampling rate: {sr} Hz")
    print(f"Duración total: {len(y)/sr:.3f} s")

    # 2. Extraer ventana
    start_sample = int(WINDOW_START * sr)
    end_sample = int((WINDOW_START + WINDOW_DURATION) * sr)

    y_window = y[start_sample:end_sample]
    t_window = np.arange(len(y_window)) / sr

    print(f"\nVentana analizada: {WINDOW_START:.3f} s a {WINDOW_START + WINDOW_DURATION:.3f} s")
    print(f"Muestras en la ventana: {len(y_window)}")

    # 3. Detectar peaks
    min_distance_samples = int(MIN_PEAK_DISTANCE_SEC * sr)

    peaks, properties = find_peaks(
        y_window,
        height=MIN_PEAK_HEIGHT,
        distance=min_distance_samples
    )

    print(f"Cantidad de peaks detectados: {len(peaks)}")

    if len(peaks) < 2:
        print("No hay suficientes peaks para estimar período.")
        return

    # 4. Estimar período T
    peak_times = peaks / sr
    periods = np.diff(peak_times)   # diferencias entre peaks

    # Estadísticas
    T_mean = np.mean(periods)
    T_std = np.std(periods)
    f0_estimated = 1 / T_mean

    print("\n=========================")
    print("ANÁLISIS DE PERÍODO")
    print("=========================")

    # Mostrar primeros períodos
    if len(periods) >= 1:
        print(f"Primer período:  {periods[0]:.6f} s")

    if len(periods) >= 2:
        print(f"Segundo período: {periods[1]:.6f} s")

    # Mostrar todos (opcional)
    print("\nTodos los períodos detectados:")
    print(periods)

    # Estadísticas
    print("\nResumen:")
    print(f"Período promedio (T): {T_mean:.6f} s")
    print(f"Desviación estándar : {T_std:.6f} s")
    print(f"Frecuencia f0 = 1/T : {f0_estimated:.2f} Hz")

    # 5. Graficar ventana con peaks
    plt.figure(figsize=(10, 4))
    plt.plot(t_window, y_window, label="Señal")
    plt.plot(peak_times, y_window[peaks], "ro", label="Peaks")

    # dibujar un período entre los dos primeros peaks
    if len(peak_times) >= 2:
        x1 = peak_times[0]
        x2 = peak_times[1]
        y_line = max(y_window) * 0.9

        plt.plot([x1, x2], [y_line, y_line], "g-", linewidth=2)
        plt.text((x1 + x2)/2, y_line, f"  T ≈ {x2-x1:.4f} s", color="green", va="bottom")

    plt.title("Ventana ampliada con peaks")
    plt.xlabel("Tiempo dentro de la ventana (s)")
    plt.ylabel("Amplitud")
    plt.legend()
    plt.tight_layout()

    if SAVE_FIGURES:
        plt.savefig(PLOT_DIR / f"{filename}_peaks_period.png", dpi=150, bbox_inches="tight")

    plt.show()


if __name__ == "__main__":
    main()