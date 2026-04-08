"""
Fuentes de datos para modelos supervisados en transporte masivo (contexto Bogotá / TM-like)
===========================================================================================

1) Datos abiertos institucionales
   - Portal de datos abiertos de Bogotá (datos.gov.co / Alcaldía): indicadores de movilidad,
     a veces series agregadas de demanda o proyectos; calidad y granularidad varían.
   - Secretaría de Movilidad: reportes de velocidad, incidentes, conteos en corredores (cuando publican).

2) GTFS y GTFS-RT (estándar de la industria)
   - GTFS estático: paradas, rutas, horarios planificados (útil como features de red y frecuencia).
   - GTFS-Realtime: retrasos, posiciones de vehículos (target ideal para predicción de tiempo real).

3) Datos de pago / validación (típicamente no públicos)
   - Smart card / QR: matrices OD agregadas, carga por hora; requiere convenios y anonimización.

4) Sensores y terceros
   - Waze/Google Traffic APIs, datos de clima (IDEAM): variables exógenas para congestión y demanda.

5) OSM / cartografía
   - OpenStreetMap: geometría de vías y paradas aproximadas para distancias y conectividad.

Si no hay acceso a APIs privadas, se usa un dataset sintético coherente con reglas del simulador
(tiempo base en aristas, hora pico, línea, número de saltos) para enseñar el flujo de ML supervisado.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor, GradientBoostingClassifier
from sklearn.metrics import classification_report, mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

# --- Grafo y reglas alineadas al ejemplo del enunciado (simplificado para generar etiquetas) ---

ESTACIONES = [
    "portal_norte",
    "calle_100",
    "calle_72",
    "calle_45",
    "av_39",
    "calle_26",
    "portal_sur",
    "hospitales",
    "centro",
    "portal_80",
    "minuto_dios",
]

CONEXIONES: dict[str, list[tuple[str, int, str]]] = {
    "portal_norte": [("calle_100", 8, "B"), ("minuto_dios", 12, "C")],
    "calle_100": [("portal_norte", 8, "B"), ("calle_72", 6, "B"), ("minuto_dios", 5, "C")],
    "calle_72": [("calle_100", 6, "B"), ("calle_45", 7, "A"), ("portal_80", 15, "D")],
    "calle_45": [("calle_72", 7, "A"), ("av_39", 3, "A"), ("centro", 5, "A")],
    "av_39": [("calle_45", 3, "A"), ("calle_26", 4, "A")],
    "calle_26": [("av_39", 4, "A"), ("centro", 3, "A"), ("hospitales", 8, "A")],
    "hospitales": [("calle_26", 8, "A"), ("portal_sur", 10, "A")],
    "portal_sur": [("hospitales", 10, "A")],
    "centro": [("calle_45", 5, "A"), ("calle_26", 3, "A"), ("portal_80", 20, "D")],
    "portal_80": [("centro", 20, "D"), ("calle_72", 15, "D"), ("minuto_dios", 10, "D")],
    "minuto_dios": [("portal_80", 10, "D"), ("calle_100", 5, "C"), ("portal_norte", 12, "C")],
}

FRECUENCIA_LINEA = {"A": 5, "B": 6, "C": 7, "D": 5}


def factor_congestion(hora_minutos: int) -> float:
    if 7 * 60 <= hora_minutos <= 9 * 60:
        return 1.5
    if 17 * 60 <= hora_minutos <= 19 * 60:
        return 1.6
    if 12 * 60 <= hora_minutos <= 14 * 60:
        return 1.2
    return 1.0


def tiempo_arista(origen: str, destino: str, hora_minutos: int) -> float | None:
    for vecino, t_base, _ in CONEXIONES.get(origen, []):
        if vecino == destino:
            return t_base * factor_congestion(hora_minutos)
    return None


def camino_mas_corto_tiempo(
    inicio: str, fin: str, hora_minutos: int
) -> tuple[list[str], list[str], float] | None:
    """Dijkstra sobre tiempo de arista + espera media + penalización simple de transbordo."""
    import heapq

    pq: list[tuple[float, str, list[str], list[str]]] = [(0.0, inicio, [inicio], [])]
    mejor: dict[str, float] = {inicio: 0.0}

    while pq:
        g, actual, ruta, lineas = heapq.heappop(pq)
        if actual == fin:
            return ruta, lineas, g
        if g > mejor.get(actual, float("inf")):
            continue
        for vecino, _, linea in CONEXIONES.get(actual, []):
            tv = tiempo_arista(actual, vecino, hora_minutos)
            if tv is None:
                continue
            espera = FRECUENCIA_LINEA[linea] / 2.0
            pen = 5.0 if lineas and lineas[-1] != linea else 0.0
            ng = g + tv + espera + pen
            if ng < mejor.get(vecino, float("inf")):
                mejor[vecino] = ng
                heapq.heappush(pq, (ng, vecino, ruta + [vecino], lineas + [linea]))
    return None


def generar_dataset(n_muestras: int, semilla: int = 42) -> pd.DataFrame:
    rng = np.random.default_rng(semilla)
    filas: list[dict] = []
    pares = [(o, d) for o in ESTACIONES for d in ESTACIONES if o != d]

    for _ in range(n_muestras):
        origen, destino = pares[rng.integers(0, len(pares))]
        dia_semana = int(rng.integers(0, 7))
        hora = int(rng.integers(5, 23))
        minuto = int(rng.integers(0, 60))
        hora_minutos = hora * 60 + minuto
        lluvia = int(rng.random() < 0.25)
        evento_especial = int(rng.random() < 0.05)

        sol = camino_mas_corto_tiempo(origen, destino, hora_minutos)
        if sol is None:
            continue
        _, lineas, tiempo_base = sol
        n_transbordos = len(set(lineas)) - 1 if lineas else 0
        tiempo_real = tiempo_base * (1.0 + 0.08 * lluvia + 0.12 * evento_especial)
        tiempo_real += rng.normal(0, 1.5)

        # Clase de congestión para clasificación supervisada (etiqueta derivada del factor horario)
        f = factor_congestion(hora_minutos)
        if f >= 1.55:
            clase_congestion = "alta"
        elif f >= 1.2:
            clase_congestion = "media"
        else:
            clase_congestion = "baja"

        filas.append(
            {
                "origen": origen,
                "destino": destino,
                "dia_semana": dia_semana,
                "hora": hora,
                "minuto": minuto,
                "hora_minutos": hora_minutos,
                "lluvia": lluvia,
                "evento_especial": evento_especial,
                "n_segmentos": len(lineas),
                "n_transbordos": max(0, n_transbordos),
                "linea_primaria": lineas[0] if lineas else "A",
                "tiempo_viaje_min": round(float(tiempo_real), 2),
                "clase_congestion": clase_congestion,
            }
        )

    return pd.DataFrame(filas)


def entrenar_regresion_tiempo(df: pd.DataFrame) -> None:
    features_cat = ["origen", "destino", "linea_primaria"]
    features_num = [
        "dia_semana",
        "hora_minutos",
        "lluvia",
        "evento_especial",
        "n_segmentos",
        "n_transbordos",
    ]
    X = df[features_cat + features_num]
    y = df["tiempo_viaje_min"]

    pre = ColumnTransformer(
        [
            ("cat", OneHotEncoder(handle_unknown="ignore"), features_cat),
            ("num", StandardScaler(), features_num),
        ]
    )
    model = RandomForestRegressor(
        n_estimators=200, max_depth=12, random_state=42, n_jobs=-1
    )
    pipe = Pipeline([("prep", pre), ("model", model)])

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    pipe.fit(X_train, y_train)
    pred = pipe.predict(X_test)
    print("--- Regresión: tiempo_viaje_min ---")
    print(f"MAE (min): {mean_absolute_error(y_test, pred):.3f}")
    print(f"R²:        {r2_score(y_test, pred):.3f}")


def entrenar_clasificacion_congestion(df: pd.DataFrame) -> None:
    features_cat = ["origen", "destino", "linea_primaria"]
    features_num = [
        "dia_semana",
        "hora_minutos",
        "lluvia",
        "evento_especial",
        "n_segmentos",
        "n_transbordos",
    ]
    X = df[features_cat + features_num]
    y = df["clase_congestion"]

    pre = ColumnTransformer(
        [
            ("cat", OneHotEncoder(handle_unknown="ignore"), features_cat),
            ("num", StandardScaler(), features_num),
        ]
    )
    model = GradientBoostingClassifier(random_state=42)
    pipe = Pipeline([("prep", pre), ("model", model)])

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    pipe.fit(X_train, y_train)
    pred = pipe.predict(X_test)
    print("--- Clasificación: clase_congestion ---")
    print(classification_report(y_test, pred, zero_division=0))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--muestras", type=int, default=2500)
    parser.add_argument(
        "--salida",
        type=Path,
        default=Path(__file__).resolve().parent / "datos_transporte_sinteticos.csv",
    )
    args = parser.parse_args()

    df = generar_dataset(args.muestras)
    args.salida.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(args.salida, index=False)
    print(f"Dataset guardado: {args.salida} ({len(df)} filas)")
    entrenar_regresion_tiempo(df)
    entrenar_clasificacion_congestion(df)


if __name__ == "__main__":
    main()
