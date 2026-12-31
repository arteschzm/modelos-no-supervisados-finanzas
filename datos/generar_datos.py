"""Genera los datos simulados del libro. Las emisoras son ficticias.

Uso: python datos/generar_datos.py
"""
from pathlib import Path

import numpy as np
import pandas as pd

CARPETA = Path(__file__).parent
rng = np.random.default_rng(42)

# Emisora: (sector, rendimiento anual, volatilidad anual, beta, precio inicial, volumen medio)
EMISORAS = {
    "ALTEÑA": ("Alimentos", 0.09, 0.15, 0.55, 48.0, 900_000),
    "BARRANCA": ("Alimentos", 0.07, 0.17, 0.60, 31.0, 650_000),
    "CHAPALA": ("Servicios públicos", 0.06, 0.13, 0.45, 72.0, 400_000),
    "MINERVA": ("Finanzas", 0.12, 0.25, 1.15, 95.0, 2_100_000),
    "TAPATIO": ("Finanzas", 0.11, 0.24, 1.10, 58.0, 1_800_000),
    "NOVATEC": ("Tecnología", 0.20, 0.36, 1.45, 120.0, 1_500_000),
    "ZAPOPIA": ("Tecnología", 0.17, 0.39, 1.50, 64.0, 1_200_000),
    "CIMATARIO": ("Materiales", 0.08, 0.29, 1.05, 40.0, 800_000),
}
fechas = pd.bdate_range("2025-01-02", "2026-06-30")
n = len(fechas)
mercado = rng.normal(0.09 / 252, 0.15 / np.sqrt(252), n)

filas = []
for emisora, (sector, mu, sigma, beta, p0, vol0) in EMISORAS.items():
    propia = np.sqrt(max(sigma**2 - (beta * 0.15) ** 2, 0.0025))
    r = (mu - beta * 0.09) / 252 + beta * mercado + rng.normal(0, propia / np.sqrt(252), n)
    r[0] = 0
    filas.append(pd.DataFrame({
        "fecha": fechas, "emisora": emisora, "sector": sector,
        "cierre": (p0 * np.exp(np.cumsum(r))).round(2),
        "volumen": (vol0 * rng.lognormal(0, 0.35, n)).astype(int),
    }))
limpio = pd.concat(filas, ignore_index=True)

# Problemas introducidos a propósito, para practicar la limpieza
sucio = limpio.copy()


def fila(emisora, fecha):
    return sucio.index[(sucio["emisora"] == emisora) & (sucio["fecha"] == fecha)][0]


for emisora, fecha in [("ALTEÑA", "2025-03-12"), ("ALTEÑA", "2025-03-13"),
                       ("MINERVA", "2025-07-08"), ("ZAPOPIA", "2025-10-21"),
                       ("CIMATARIO", "2026-02-10")]:
    sucio.loc[fila(emisora, fecha), "cierre"] = np.nan
sucio.loc[fila("TAPATIO", "2025-09-09"), "cierre"] *= 100          # capturado en centavos
sucio.loc[fila("CHAPALA", "2025-05-20"), "volumen"] = 0             # día sin operación
sucio = pd.concat([sucio, sucio.loc[[fila("NOVATEC", "2025-11-18")]]])  # renglón duplicado
sucio.sort_values(["emisora", "fecha"]).to_csv(CARPETA / "precios_emisoras.csv", index=False)

# Reportes trimestrales con fecha de publicación
cortes = pd.to_datetime(["2024-12-31", "2025-03-31", "2025-06-30", "2025-09-30",
                         "2025-12-31", "2026-03-31"])
rep = []
for emisora, (sector, *_resto) in EMISORAS.items():
    ingresos = rng.uniform(800, 4000)
    margen = rng.uniform(0.06, 0.18)
    activos = ingresos * rng.uniform(4, 8)
    apalancamiento = rng.uniform(0.25, 0.65)
    for corte in cortes:
        ingresos *= 1 + rng.normal(0.015, 0.03)
        dias = int(rng.integers(45, 75)) if corte.month == 12 else int(rng.integers(20, 40))
        factor = 1000 if emisora == "BARRANCA" else 1               # reporta en miles
        rep.append({
            "emisora": emisora, "fecha_corte": corte,
            "fecha_publicacion": corte + pd.Timedelta(days=dias),
            "unidad": "miles de pesos" if factor == 1000 else "millones de pesos",
            "ingresos": round(ingresos * factor, 1),
            "utilidad": round(ingresos * (margen + rng.normal(0, 0.01)) * factor, 1),
            "deuda": round(activos * (apalancamiento + rng.normal(0, 0.01)) * factor, 1),
            "activos": round(activos * factor, 1),
        })
pd.DataFrame(rep).to_csv(CARPETA / "reportes_trimestrales.csv", index=False)
