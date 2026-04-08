#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
01_fft_analysis.py

Carga un archivo de audio, grafica señal y espectro (FFT)
y guarda las figuras opcionalmente.
"""

import numpy as np
import matplotlib.pyplot as plt
import librosa
from pathlib import Path

# CONFIGURACIÓN
AUDIO_PATH = "data/vowels/vocal_a_jose_vera.wav"  # <-- cambiar por cada estudiante
SAVE_FIGURES = True  # <-- cambiar a False si no quieres guardar

# Rutas
BASE_DIR = Path(__file__).resolve().parent.parent
PLOT_DIR = BASE_DIR / "results" / "plots"
PLOT_DIR.mkdir(parents=True, exist_ok=True)

# nombre base del archivo
filename = Path(AUDIO_PATH).stem

# 1. Cargar audio
y, sr = librosa.load(AUDIO_PATH, sr=None)

print("Sampling rate:", sr)
print("Duración:", len(y) / sr, "segundos")

# 2. Señal en el tiempo
t = np.arange(len(y)) / sr

plt.figure()
plt.plot(t, y)
plt.title("Señal en el tiempo")
plt.xlabel("Tiempo (s)")
plt.ylabel("Amplitud")

if SAVE_FIGURES:
    plt.savefig(PLOT_DIR / f"{filename}_waveform.png", dpi=150)

plt.show()

# 3. FFT
Y = np.fft.fft(y)
freqs = np.fft.fftfreq(len(Y), 1/sr)

mask = freqs > 0
freqs = freqs[mask]
magnitude = np.abs(Y)[mask]

# 4. Espectro
plt.figure()
plt.plot(freqs, magnitude)
plt.title("Espectro de frecuencia (FFT)")
plt.xlabel("Frecuencia (Hz)")
plt.ylabel("Magnitud")
plt.xlim(0, 1000)

if SAVE_FIGURES:
    plt.savefig(PLOT_DIR / f"{filename}_fft.png", dpi=150)

plt.show()