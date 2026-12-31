"""Generador reproducible de los datos simulados de la Parte II.

Todos los conjuntos generados por este script (salvo perfil_10_acciones_cap06.csv,
que transcribe la tabla didáctica de clase) son SINTÉTICOS (random_state=42) para
fines docentes y reproducibilidad sin conexión.
"""

from pathlib import Path
import numpy as np
import pandas as pd

SEED = 42
OUT_DIR = Path(__file__).resolve().parent


def generar_perfil_10_acciones_cap06() -> pd.DataFrame:
    """Tabla de 10 acciones reportada en la lámina del Cap. 6 (ene–jun 2026)."""
    filas = [
        ("AAPL", 14.0, 26.0, 0.81, -13.0, -2.3),
        ("MSFT", -48.0, 34.0, 0.80, -27.0, -3.5),
        ("NVDA", 12.0, 38.0, 1.89, -18.0, -4.3),
        ("TSLA", -8.0, 42.0, 1.93, -24.0, -4.2),
        ("INTC", 261.0, 86.0, 2.86, -24.0, -6.4),
        ("SONY", -53.0, 32.0, 0.83, -25.0, -3.1),
        ("JPM", 3.0, 24.0, 0.72, -15.0, -2.5),
        ("XOM", 25.0, 30.0, -0.71, -20.0, -3.5),
        ("JNJ", 44.0, 19.0, -0.16, -11.0, -1.8),
        ("KO", 36.0, 19.0, -0.29, -8.0, -1.7),
    ]
    return pd.DataFrame(
        filas, columns=["Ticker", "ret_anual", "vol_anual", "beta", "max_dd", "var95"]
    )


def generar_fondos_120_simulados() -> pd.DataFrame:
    """Genera 120 fondos simulados en 4 estilos (30 cada uno), inspirado en la lámina del Cap. 8."""
    rng = np.random.default_rng(SEED)
    # (rend_%, vol_%, beta, dias_liq_mediana, rend_sd, vol_sd, beta_sd, dd_factor, liq_sigma)
    estilos = {
        "Deuda corto plazo": (7.0, 1.5, 0.05, 1.0, 0.6, 0.35, 0.04, -1.6, 0.25),
        "Balanceado":        (9.5, 9.5, 0.60, 2.2, 1.1, 1.4,  0.11, -1.6, 0.35),
        "Renta variable":    (11.5, 15.0, 0.90, 3.0, 1.6, 2.2, 0.14, -1.7, 0.35),
        "Alternativo":       (10.5, 9.0, 0.35, 45.0, 1.2, 1.5, 0.10, -1.6, 0.28),
    }

    filas = []
    idx = 0
    for nombre, (rm, vm, bm, lm, rsd, vsd, bsd, ddf, lsig) in estilos.items():
        for _ in range(30):
            rend = rng.normal(rm, rsd)
            vol = max(0.5, rng.normal(vm, vsd))
            beta = rng.normal(bm, bsd)
            max_dd = min(-0.5, ddf * vol + rng.normal(0.0, 1.2))
            dias_liq = max(0.5, float(lm * np.exp(rng.normal(0.0, lsig))))
            activos_mdp = float(np.round(rng.lognormal(mean=np.log(2800), sigma=0.65), 1))
            filas.append({
                "fondo_id": f"F{idx:03d}",
                "rendimiento": round(rend, 2),
                "volatilidad": round(vol, 2),
                "max_drawdown": round(max_dd, 2),
                "beta": round(beta, 2),
                "dias_liquidacion": round(dias_liq, 1),
                "activos_mdp": activos_mdp,
                "estilo_real": nombre,
            })
            idx += 1

    return pd.DataFrame(filas)


def generar_activos_20_simulados() -> pd.DataFrame:
    """Simula rendimientos logarítmicos diarios de 20 activos (2 años: 504 días hábiles).

    Estructura latente de 4 bloques (cíclicos, salud, consumo básico, refugio) con
    correlaciones internas altas y un cambio moderado de volatilidad/correlación
    en el año 2 para ilustrar seguimiento fuera de muestra.
    """
    rng = np.random.default_rng(SEED)
    fechas = pd.bdate_range("2025-01-02", periods=504)
    n = len(fechas)

    # 20 activos inspirados en el laboratorio de Cap. 9 (6 sectores + oro GLD + bonos TLT)
    catalogo = [
        ("TEC1", "Tecnología", "Ciclico", 0.0006, 0.017),
        ("TEC2", "Tecnología", "Ciclico", 0.0005, 0.016),
        ("TEC3", "Tecnología", "Ciclico", 0.0007, 0.019),
        ("BAN1", "Finanzas",   "Ciclico", 0.0004, 0.015),
        ("BAN2", "Finanzas",   "Ciclico", 0.0004, 0.016),
        ("IND1", "Industria",  "Ciclico", 0.0003, 0.014),
        ("IND2", "Industria",  "Ciclico", 0.0003, 0.015),
        ("ENE1", "Energía",    "Ciclico", 0.0002, 0.018),
        ("ENE2", "Energía",    "Ciclico", 0.0003, 0.017),
        ("SAL1", "Salud",      "Salud",   0.0004, 0.011),
        ("SAL2", "Salud",      "Salud",   0.0003, 0.012),
        ("SAL3", "Salud",      "Salud",   0.0003, 0.011),
        ("SAL4", "Salud",      "Salud",   0.0004, 0.013),
        ("CON1", "Consumo",    "Consumo", 0.0003, 0.010),
        ("CON2", "Consumo",    "Consumo", 0.0002, 0.009),
        ("CON3", "Consumo",    "Consumo", 0.0003, 0.010),
        ("CON4", "Consumo",    "Consumo", 0.0002, 0.011),
        ("GLD",  "Oro",        "Refugio", 0.0003, 0.009),
        ("TLT",  "Bonos",      "Refugio", 0.0001, 0.008),
        ("IEF",  "Bonos",      "Refugio", 0.00015, 0.006),
    ]

    # Factores por bloque (con correlación baja entre bloques)
    f_global = rng.normal(0.0, 0.005, size=n)
    f_cic = rng.normal(0.0, 0.012, size=n)
    f_sal = rng.normal(0.0, 0.008, size=n)
    f_con = rng.normal(0.0, 0.007, size=n)
    f_ref = rng.normal(0.0, 0.006, size=n)

    # En el segundo año (días >= 252), inyectamos un estrés breve y ligera migración de ENE2
    estres_mask = np.zeros(n, dtype=bool)
    estres_mask[330:390] = True
    f_global[estres_mask] *= 2.1

    data = {"Date": fechas.strftime("%Y-%m-%d")}
    meta = []
    for ticker, sector, bloque, mu, sig in catalogo:
        idio = rng.normal(mu, sig * 0.55, size=n)
        if bloque == "Ciclico":
            ret = 0.65 * f_global + 0.85 * f_cic + idio
        elif bloque == "Salud":
            ret = 0.25 * f_global + 0.90 * f_sal + idio
        elif bloque == "Consumo":
            ret = 0.20 * f_global + 0.90 * f_con + idio
        else:
            ret = -0.15 * f_global + 0.92 * f_ref + idio

        # Simular migración y mayor volatilidad para ENE2 en el último trimestre del año 2
        if ticker == "ENE2":
            ret[390:] = 0.15 * f_global[390:] + 0.95 * f_ref[390:] + rng.normal(0.0, sig * 1.6, size=n - 390)
        # Simular aumento fuerte de volatilidad en TEC3 en año 2 (> 1.5x)
        if ticker == "TEC3":
            ret[252:] *= 1.65

        data[ticker] = np.round(ret, 6)
        meta.append({"Ticker": ticker, "Sector": sector})

    df_ret = pd.DataFrame(data)
    df_meta = pd.DataFrame(meta)
    return df_ret, df_meta


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    df_10 = generar_perfil_10_acciones_cap06()
    df_10.to_csv(OUT_DIR / "perfil_10_acciones_cap06.csv", index=False)

    df_fondos = generar_fondos_120_simulados()
    df_fondos.to_csv(OUT_DIR / "fondos_120_simulados.csv", index=False)

    df_ret, df_meta = generar_activos_20_simulados()
    df_ret.to_csv(OUT_DIR / "activos_20_retornos_simulados.csv", index=False)
    df_meta.to_csv(OUT_DIR / "activos_20_sectores.csv", index=False)

    print("Generado perfil_10_acciones_cap06.csv:", df_10.shape)
    print("Generado fondos_120_simulados.csv:", df_fondos.shape)
    print("Generado activos_20_retornos_simulados.csv:", df_ret.shape)
    print("Generado activos_20_sectores.csv:", df_meta.shape)


if __name__ == "__main__":
    main()
