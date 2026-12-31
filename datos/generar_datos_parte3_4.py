"""Generador reproducible de los datos simulados de las Partes III y IV.

Todos los conjuntos generados por este script son SINTÉTICOS (random_state=42)
con fines didácticos y reproducibilidad sin conexión ni descargas en vivo.
"""

from pathlib import Path
import numpy as np
import pandas as pd

SEED = 42
OUT_DIR = Path(__file__).resolve().parent


def generar_bmv_12_simulado() -> pd.DataFrame:
    """Simula rendimientos diarios de 12 emisoras ficticias (4 sectores × 3) durante 1,000 días."""
    rng = np.random.default_rng(SEED)
    fechas = pd.bdate_range("2022-01-03", periods=1000)
    n = len(fechas)

    # Factores comunes: mercado + 4 sectores
    f_mkt = rng.normal(0.0, 0.0085, size=n)
    f_fin = rng.normal(0.0, 0.009, size=n)
    f_aer = rng.normal(0.0, 0.010, size=n)
    f_mat = rng.normal(0.0, 0.011, size=n)
    f_con = rng.normal(0.0, 0.007, size=n)

    # Emisoras ilustrativas (códigos ficticios agrupados por sector)
    espec = [
        ("FIN1", f_fin, 1.05, 0.007), ("FIN2", f_fin, 0.98, 0.007), ("FIN3", f_fin, 1.12, 0.008),
        ("AER1", f_aer, 0.95, 0.008), ("AER2", f_aer, 0.90, 0.007), ("AER3", f_aer, 1.00, 0.008),
        ("MAT1", f_mat, 1.10, 0.009), ("MAT2", f_mat, 1.05, 0.008), ("MAT3", f_mat, 1.15, 0.009),
        ("CON1", f_con, 0.70, 0.006), ("CON2", f_con, 0.65, 0.006), ("CON3", f_con, 0.72, 0.006),
    ]

    data = {"Date": fechas.strftime("%Y-%m-%d")}
    for t, fs, beta, sd_idio in espec:
        r = 0.0003 + beta * f_mkt + fs + rng.normal(0.0, sd_idio, size=n)
        # Inyectar un choque idiosincrático fuerte en AER3 para ilustrar anomalías por error de reconstrucción
        if t == "AER3":
            r[700] -= 0.14
        data[t] = np.round(r, 6)

    return pd.DataFrame(data)


def generar_finpago_mx_simulado() -> pd.DataFrame:
    """Simula 20,000 transacciones de pagos con tarjeta (1.5 % fraude) para FinPago MX."""
    rng = np.random.default_rng(SEED)
    n_norm = 19700
    n_f_ev = 150
    n_f_cam = 150

    norm = pd.DataFrame({
        "monto": np.round(np.clip(rng.lognormal(np.log(650), 0.75, n_norm), 25, 25000), 2),
        "hora": np.round(np.clip(rng.normal(15.0, 3.6, n_norm), 0, 23.9), 2),
        "distancia_km": np.round(np.clip(rng.exponential(12.0, n_norm), 0.1, 200), 2),
        "tx_24h": rng.poisson(2.1, n_norm) + 1,
        "dias_cuenta": np.round(np.clip(rng.gamma(4.0, 120.0, n_norm), 15, 2000), 0),
        "es_fraude": 0,
    })
    f_ev = pd.DataFrame({
        "monto": np.round(np.clip(rng.lognormal(np.log(9500), 0.55, n_f_ev), 3000, 65000), 2),
        "hora": np.round(rng.uniform(0.5, 5.0, n_f_ev), 2),
        "distancia_km": np.round(np.clip(rng.normal(380, 90, n_f_ev), 120, 900), 2),
        "tx_24h": rng.poisson(9.0, n_f_ev) + 5,
        "dias_cuenta": np.round(np.clip(rng.uniform(1, 25, n_f_ev), 1, 40), 0),
        "es_fraude": 1,
    })
    f_cam = pd.DataFrame({
        "monto": np.round(np.clip(rng.lognormal(np.log(2400), 0.65, n_f_cam), 300, 18000), 2),
        "hora": np.round(np.clip(rng.normal(12.5, 5.5, n_f_cam), 0, 23.9), 2),
        "distancia_km": np.round(np.clip(rng.exponential(55.0, n_f_cam), 1, 350), 2),
        "tx_24h": rng.poisson(4.5, n_f_cam) + 2,
        "dias_cuenta": np.round(np.clip(rng.gamma(2.0, 70.0, n_f_cam), 5, 800), 0),
        "es_fraude": 1,
    })

    df = pd.concat([norm, f_ev, f_cam], ignore_index=True)
    df = df.sample(frac=1.0, random_state=SEED).reset_index(drop=True)
    df.insert(0, "tx_id", [f"TX{i:05d}" for i in range(1, len(df) + 1)])
    return df


def generar_100_tickers_simulados() -> pd.DataFrame:
    """Simula 100 tickers (10 sectores × 10) durante 187 días hábiles (ene–sep 2026)."""
    rng = np.random.default_rng(SEED)
    fechas = pd.bdate_range("2026-01-02", periods=187)
    n_dias = len(fechas)

    sectores = [
        ("Tecnología",      0.0014, 0.021, 1.25),
        ("Semiconductores", 0.0018, 0.026, 1.38),
        ("Consumo básico",  0.0005, 0.011, 0.65),
        ("Servicios púb.",  0.0006, 0.010, 0.58),
        ("Salud",           0.0007, 0.013, 0.78),
        ("Finanzas",        0.0009, 0.016, 1.05),
        ("Industria",       0.0006, 0.017, 1.08),
        ("Energía",        -0.0003, 0.020, 1.00),
        ("Materiales",      0.0008, 0.019, 1.12),
        ("Comunicación",    0.0004, 0.018, 1.04),
    ]

    f_mkt = rng.normal(0.0, 0.009, size=n_dias)
    filas = []
    for s_idx, (sec_nombre, mu_s, vol_s, beta_s) in enumerate(sectores):
        f_sec = rng.normal(0.0, vol_s * 0.45, size=n_dias)
        for j in range(10):
            ticker = f"S{s_idx:01d}T{j:01d}"
            p0 = float(rng.uniform(25, 350))
            beta_i = max(0.3, beta_s + rng.normal(0.0, 0.14))
            mu_i = mu_s + rng.normal(0.0, 0.0008)
            vol_i = max(0.007, vol_s * 0.55 + rng.normal(0.0, 0.003))
            rets = mu_i + beta_i * f_mkt + f_sec + rng.normal(0.0, vol_i, size=n_dias)
            rets[0] = 0.0

            vol_base = int(rng.lognormal(np.log(8_000_000), 0.7))
            vols = np.round(vol_base * np.exp(rng.normal(0.0, 0.28, size=n_dias))).astype(int)

            # Plantar eventos claros para ilustrar alertas y grupo "Eventos de volumen"
            if ticker in ("S1T9", "S6T8", "S9T9"):
                dia_ev = 90 + (s_idx * 5) % 60
                vols[dia_ev] = int(vols[dia_ev] * rng.uniform(6.2, 8.0))
                rets[dia_ev] += rng.choice([-0.085, 0.095])
            if ticker == "S7T9":  # deterioro fuerte
                rets -= 0.0028
                rets[120] -= 0.09
            if ticker == "S8T9":  # ganancia alta con caída diaria extrema
                rets += 0.0032
                rets[60] -= 0.11

            precios = np.round(p0 * np.exp(np.cumsum(rets)), 2)
            for f, c, v in zip(fechas, precios, vols):
                filas.append({
                    "Fecha": f.strftime("%Y-%m-%d"),
                    "Ticker": ticker,
                    "Sector": sec_nombre,
                    "Cierre": float(c),
                    "Volumen": int(v),
                })

    return pd.DataFrame(filas)


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    bmv = generar_bmv_12_simulado()
    bmv.to_csv(OUT_DIR / "bmv_12_retornos_simulados.csv", index=False)

    fp = generar_finpago_mx_simulado()
    fp.to_csv(OUT_DIR / "finpago_mx_simulado.csv", index=False)

    t100 = generar_100_tickers_simulados()
    t100.to_csv(OUT_DIR / "precios_100_tickers_simulados.csv", index=False)

    print("Generado bmv_12_retornos_simulados.csv:", bmv.shape)
    print("Generado finpago_mx_simulado.csv:", fp.shape)
    print("Generado precios_100_tickers_simulados.csv:", t100.shape)


if __name__ == "__main__":
    main()
