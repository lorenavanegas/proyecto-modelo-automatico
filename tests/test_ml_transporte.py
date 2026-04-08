"""Pruebas automáticas del módulo de generación de datos y reglas de congestión."""

import unittest
from pathlib import Path

import pandas as pd

from ml_transporte_supervisado import (
    CONEXIONES,
    ESTACIONES,
    camino_mas_corto_tiempo,
    factor_congestion,
    generar_dataset,
    tiempo_arista,
)


class TestReglasGrafo(unittest.TestCase):
    def test_factor_congestion_pico_manana(self):
        self.assertEqual(factor_congestion(8 * 60), 1.5)

    def test_factor_congestion_valle(self):
        self.assertEqual(factor_congestion(10 * 60), 1.0)

    def test_tiempo_arista_existe(self):
        t = tiempo_arista("portal_norte", "calle_100", 10 * 60)
        self.assertIsNotNone(t)
        self.assertAlmostEqual(t, 8.0)

    def test_camino_entre_estaciones(self):
        sol = camino_mas_corto_tiempo("portal_norte", "calle_26", 10 * 60)
        self.assertIsNotNone(sol)
        ruta, lineas, costo = sol
        self.assertEqual(ruta[0], "portal_norte")
        self.assertEqual(ruta[-1], "calle_26")
        self.assertGreater(costo, 0)
        self.assertEqual(len(lineas), len(ruta) - 1)

    def test_todas_estaciones_tienen_grafo(self):
        for e in ESTACIONES:
            self.assertIn(e, CONEXIONES)


class TestDataset(unittest.TestCase):
    def test_generar_dataset_no_vacio(self):
        df = generar_dataset(200, semilla=0)
        self.assertGreater(len(df), 0)
        self.assertIsInstance(df, pd.DataFrame)

    def test_columnas_esperadas(self):
        df = generar_dataset(50, semilla=1)
        cols = set(df.columns)
        self.assertIn("tiempo_viaje_min", cols)
        self.assertIn("clase_congestion", cols)
        self.assertIn("origen", cols)
        self.assertIn("destino", cols)

    def test_archivo_csv_opcional_si_existe(self):
        csv_path = Path(__file__).resolve().parent.parent / "datos_transporte_sinteticos.csv"
        if csv_path.is_file():
            df = pd.read_csv(csv_path)
            self.assertGreater(len(df), 0)


if __name__ == "__main__":
    unittest.main()
