# Proyecto: ML supervisado para transporte masivo (dataset sintético)

## Contenido del repositorio

| Elemento | Descripción |
|----------|-------------|
| `datos_transporte_sinteticos.csv` | Archivo de datos (generado; debe subirse al repo si el tutor debe descargarlo sin ejecutar código). |
| `ml_transporte_supervisado.py` | Código fuente: generación de datos y entrenamiento de modelos. |
| `requirements.txt` | Lista de librerías Python necesarias. |
| `docs/DESCRIPCION_DE_LOS_DATOS.md` | Descripción de los datos (exportar a PDF si el entregable lo pide). |
| `docs/PRUEBAS_REALIZADAS.md` | Descripción de las pruebas y comandos para repetirlas. |
| `tests/test_ml_transporte.py` | Pruebas automáticas. |

## Instalación rápida (después de instalar Python)

```text
cd ruta\al\proyecto\transporte_ml
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Comandos principales

**Generar datos y entrenar modelos:**

```text
python ml_transporte_supervisado.py --muestras 3000
```

**Ejecutar pruebas:**

```text
python -m unittest discover -s tests -v
```

La guía detallada para personas sin experiencia está en `docs/GUIA_PASOS_DESDE_CERO_Y_ENTREGA.md`.
