# Pruebas realizadas al componente desarrollado

## 1. Alcance

Se documentan las pruebas aplicadas al código Python del proyecto, en particular:

- Reglas del grafo (congestión, tiempos entre estaciones conectadas).
- Generación del dataset y presencia de columnas esperadas.
- Existencia del archivo CSV en el repositorio (si fue generado y subido).

## 2. Pruebas automáticas (unit tests)

**Herramienta:** módulo estándar `unittest` de Python (no requiere instalar pytest).

**Ubicación:** carpeta `tests/`, archivo `test_ml_transporte.py`.

### Cómo ejecutarlas (desde la raíz del proyecto)

En PowerShell o CMD, estando en la carpeta del repositorio (donde está `ml_transporte_supervisado.py`):

```text
python -m unittest discover -s tests -v
```

**Requisito:** tener instaladas las dependencias del proyecto (`pip install -r requirements.txt`).

### Casos incluidos (resumen)

| Prueba | Qué verifica |
|--------|----------------|
| `test_factor_congestion_pico_manana` | A las 08:00 el factor de congestión es 1.5. |
| `test_factor_congestion_valle` | A las 10:00 en valle el factor es 1.0. |
| `test_tiempo_arista_existe` | Existe tiempo entre `portal_norte` y `calle_100` y coincide con el valor base escalado en valle. |
| `test_camino_entre_estaciones` | Existe ruta de `portal_norte` a `calle_26`; la ruta comienza y termina bien; hay una línea por tramo. |
| `test_todas_estaciones_tienen_grafo` | Cada estación definida tiene entrada en el diccionario de conexiones. |
| `test_generar_dataset_no_vacio` | `generar_dataset(200)` devuelve un `DataFrame` con filas. |
| `test_columnas_esperadas` | El dataset incluye `tiempo_viaje_min`, `clase_congestion`, `origen`, `destino`. |
| `test_archivo_csv_opcional_si_existe` | Si existe `datos_transporte_sinteticos.csv` en la raíz, se puede leer y no está vacío. |

### Resultado esperado

Al final debe aparecer una línea similar a:

```text
Ran 8 tests in ...s

OK
```

Si alguna prueba falla, el comando termina con código distinto de cero y muestra el nombre del caso fallido.

## 3. Prueba manual del script principal (end-to-end)

**Objetivo:** comprobar que el script genera el CSV y entrena los modelos sin errores.

**Comando:**

```text
python ml_transporte_supervisado.py --muestras 500
```

**Salida esperada (ejemplo):**

- Mensaje indicando dónde se guardó el CSV y cuántas filas tiene.
- Bloque **Regresión: tiempo_viaje_min** con MAE y R².
- Bloque **Clasificación: clase_congestion** con `precision`, `recall`, `f1-score` por clase.

Los valores numéricos exactos pueden variar según la versión de librerías y el número de muestras.

## 4. Registro para el informe / video

Se recomienda capturar una captura de pantalla o copiar el texto de la terminal después de:

1. `python -m unittest discover -s tests -v`
2. `python ml_transporte_supervisado.py --muestras 500`

Eso sirve como evidencia de que las pruebas y el flujo completo funcionan en la máquina del equipo.
