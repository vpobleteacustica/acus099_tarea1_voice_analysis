#!/bin/bash

echo "Creating project structure for signals_voice_lab..."

# Carpetas principales
mkdir -p data/vowels
mkdir -p notebooks
mkdir -p scripts
mkdir -p results/plots
mkdir -p results/audio

# Archivos base
touch README.md
touch requirements.txt

# Notebook inicial
touch notebooks/01_exploring_voice.ipynb

# Script de utilidades
touch scripts/utils_audio.py

# Archivo .gitkeep para mantener carpetas vacías
touch data/vowels/.gitkeep
touch results/plots/.gitkeep
touch results/audio/.gitkeep

echo "Project structure created successfully!"