# ACUS 099 — Tarea 1: Explorando tu voz

---

## Objetivo

En esta actividad trabajarás con tu propia voz para introducir conceptos fundamentales de:

- procesamiento de señales
- análisis de datos
- pensamiento científico

A lo largo de esta tarea aprenderás a:

- visualizar señales
- analizar frecuencias
- extraer información relevante (f0)
- comprender periodicidad (T)
- conectar tiempo y frecuencia (f0 = 1/T)
- formular hipótesis
- validar resultados
- construir un modelo simple de clasificación

---

## Datos

Cada estudiante grabó una vocal sostenida.

Ubicación:
data/vowels/

Formato:
vocal_<vocal>_<nombre>.wav

Ejemplo:
vocal_a_jose_vera.wav

---

## PARTE 1 — Exploración de la señal

### Paso 1: Cargar el audio

Usa `librosa` para cargar tu archivo.

---

### Paso 2: Visualizar la señal en el tiempo

Grafica:

- eje X → tiempo
- eje Y → amplitud

---

### Preguntas

- ¿La señal es periódica?
- ¿Se repite un patrón?
- ¿Qué representa físicamente esta señal?

---

## PARTE 2 — Espectro de frecuencia (FFT)

Ejecuta:

python scripts/01_fft_analysis.py

---

### Interpretación

- eje X → frecuencia (Hz)
- eje Y → magnitud

---

### Preguntas

- ¿Dónde está la mayor energía?
- ¿Hay un peak dominante?
- ¿Ese peak se relaciona con f0?

---

## PARTE 3 — Zoom temporal (Slicing)

Ejecuta:

python scripts/02_waveform_slicing.py

---

### Idea clave

Analizamos una ventana pequeña para observar periodicidad.

---

### Preguntas

- ¿Por qué es más fácil ver periodicidad en una ventana?
- ¿Qué ocurre si cambias el tamaño de la ventana?

---

## PARTE 4 — Período y frecuencia (T → f0)

Ejecuta:

python scripts/03_period_from_peaks.py

---

### Interpretación

- peaks → repetición
- distancia entre peaks → período T
- f0 = 1/T

---

### Preguntas

- ¿Los peaks aparecen regularmente?
- ¿Todos los períodos son iguales?
- ¿Qué significa la desviación estándar?

---

## PARTE 5 — Frecuencia fundamental automática

Ejecuta:

python scripts/03_compute_f0_all_students.py

---

## PARTE 6 — Visualización de datos

Ejecuta:

python scripts/04_plot_f0_results.py

---

## PARTE 7 — Estadística

Ejecuta:

python scripts/05_statistical_analysis_f0.py

---

## PARTE 8 — Clasificación

Ejecuta:

python scripts/06_simple_classifier.py

---

## PARTE 9 — Optimización

Ejecuta:

python scripts/07_find_best_threshold.py

---

## Entregable

Debes entregar:

- 1 figura de la señal en el tiempo
- 1 figura del espectro (FFT)
- 1 figura de la ventana con peaks
- respuestas a las preguntas planteadas
- breve reflexión final

---

## Rúbrica de Evaluación

| Criterio | Descripción | Puntaje |
|----------|------------|--------|
| Señal en el tiempo | Carga y visualización correcta | 10 pts |
| FFT | Interpretación del espectro | 15 pts |
| Slicing | Comprensión de la ventana | 15 pts |
| Período T | Cálculo correcto | 15 pts |
| f0 = 1/T | Comprensión de la relación | 15 pts |
| Análisis | Interpretación de gráficos | 10 pts |
| Estadística | Interpretación del p-value | 10 pts |
| Clasificación | Comprensión del modelo | 5 pts |
| Reflexión | Análisis personal | 5 pts |

---

## Conclusión

- la señal de voz es aproximadamente periódica
- el período permite estimar f0
- modelos simples pueden funcionar en datos simples

---

## Mensaje final

Esta actividad no es solo programar.

Es aprender a:

- observar
- medir
- interpretar
- modelar

Bienvenido al procesamiento de señales y a la minería de datos.
