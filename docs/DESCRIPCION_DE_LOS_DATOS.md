# Descripción de los datos — Transporte masivo (dataset sintético)

## 1. Origen y propósito

No se dispuso de un feed público en tiempo real (por ejemplo GTFS-RT) ni de datos de validación de tarjeta para este ejercicio. Por ello se generó un **dataset sintético** coherente con un grafo de estaciones tipo corredor masivo y reglas de tiempo/congestión inspiradas en un sistema BRT (p. ej. TransMilenio, solo como referencia conceptual).

El objetivo del dataset es entrenar modelos de **aprendizaje supervisado**:

- **Regresión:** predecir `tiempo_viaje_min` (minutos).
- **Clasificación:** predecir `clase_congestion` (`baja`, `media`, `alta`).

## 2. Archivo de datos

- **Nombre sugerido en el repositorio:** `datos_transporte_sinteticos.csv`
- **Formato:** CSV (valores separados por coma), codificación UTF-8.
- **Generación:** ejecutando el script `ml_transporte_supervisado.py` con el argumento `--muestras` (ver `README.md` o la guía de pasos del proyecto).

## 3. Diccionario de variables (columnas)

| Columna | Tipo | Descripción |
|--------|------|-------------|
| `origen` | texto (código) | Código interno de estación de origen (ej. `portal_norte`). |
| `destino` | texto (código) | Código interno de estación de destino. |
| `dia_semana` | entero 0–6 | Día de la semana simulado (0 = domingo … 6 = sábado, convención `pandas`/`datetime`). |
| `hora` | entero 0–23 | Hora del día simulada. |
| `minuto` | entero 0–59 | Minuto simulado. |
| `hora_minutos` | entero | Minutos desde medianoche (`hora * 60 + minuto`), útil como feature continua. |
| `lluvia` | 0 o 1 | Indicador de lluvia (perturbación artificial sobre el tiempo). |
| `evento_especial` | 0 o 1 | Indicador de evento que aumenta el tiempo (simulación de incidente o alta demanda). |
| `n_segmentos` | entero | Número de tramos (aristas) en la ruta calculada. |
| `n_transbordos` | entero | Número de cambios de línea distintos en la ruta (≥ 0). |
| `linea_primaria` | texto | Línea usada en el primer tramo (`A`, `B`, `C`, `D`). |
| `tiempo_viaje_min` | decimal | **Variable objetivo (regresión):** tiempo total estimado en minutos (incluye ruido gaussiano leve). |
| `clase_congestion` | texto | **Variable objetivo (clasificación):** derivada de la franja horaria según factor de congestión del modelo (`baja`, `media`, `alta`). |

## 4. Cobertura y limitaciones

- Las estaciones y conexiones son un **subconjunto fijo** definido en código; no reflejan el mapa oficial completo.
- Los tiempos se calculan con una **función determinista del grafo** más ruido; no provienen de sensores reales.
- La etiqueta `clase_congestion` está **muy correlacionada con la hora**; en un trabajo con datos reales se usarían retrasos observados o velocidades medidas.

## 5. Uso académico

Este conjunto sirve para demostrar el flujo: datos → entrenamiento → métricas (MAE, R², informe de clasificación). Para un producto real habría que sustituir el CSV por datos históricos validados y documentar licencias y privacidad.
