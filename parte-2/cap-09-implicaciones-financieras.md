---
title: "Cap. 9. Implicaciones financieras y reglas de decisión"
short_title: "9. Implicaciones financieras y reglas de decisión"
---

*Tema 2.4 del programa: uso en portafolios y seguimiento (2.4.1); reglas de decisión iniciales (2.4.2).*

## La pregunta financiera

Una asesora patrimonial de León construye un portafolio de **20 acciones repartidas en 10 sectores** y lo presenta como «bien diversificado». Durante una caída fuerte del mercado, 15 de las 20 acciones bajan el mismo día. Al analizar las correlaciones, descubre que en realidad había solo tres grupos de comportamiento (cíclicos, defensivos y refugio) y que **el 55 % del capital** estaba concentrado en un solo grupo. **¿Qué hace distinto un comité después de conocer los grupos?**

Agrupar descubre estructura; decidir exige convertir esa estructura en **pesos**, **seguimiento en el tiempo** y **reglas explícitas** con responsable y fecha de revisión.

:::{admonition} Al terminar este capítulo podrás
:class: tip
- Distinguir entre diversificación aparente (por sectores) y diversificación real (por comovimiento).
- Calcular pesos por clúster y la razón de diversificación (DR) para evaluar un portafolio fuera de muestra.
- Diseñar un esquema de seguimiento con ventanas móviles (ARI) y reglas de decisión `R0`–`R4`.
:::

## Agrupar por perfil frente a agrupar por comovimiento

En finanzas no es lo mismo agrupar activos por **características** (capítulo 8: rendimiento, volatilidad, beta, liquidez) que por **comovimiento** (correlación de rendimientos diarios):

- **Por características:** responde *«¿qué perfil tiene cada activo?»*. Sirve para seleccionar el universo y armar categorías de producto.
- **Por comovimiento:** responde *«¿qué activos se mueven como uno solo?»*. Sirve para diversificar y asignar pesos.

Markowitz {cite:p}`markowitz1952` mostró que el riesgo total del portafolio depende de cómo se mueven juntos los activos, no de cuántos nombres hay en la cartera:

$$
\sigma_p^2 = w^\top \Sigma w
$$ (eq-var-port)

donde:

- $w$: vector columna de pesos asignados a cada activo ($\sum_i w_i = 1$).
- $\Sigma$: matriz de covarianzas entre los rendimientos de los activos.
- $\sigma_p^2$: varianza total del portafolio (su raíz cuadrada $\sigma_p$ es la volatilidad).

Para agrupar por comovimiento convertimos la correlación $\rho_{ij}$ en distancia métrica $d_{ij} = \sqrt{2(1 - \rho_{ij})}$ {cite:p}`mantegna1999`, como vimos en el [capítulo 7](cap-07-clustering-jerarquico.md).

## Uso en portafolios: pesos por clúster y diversificación

Existen tres formas sencillas de usar los grupos en una cartera: (1) elegir un representante por grupo para evitar redundancia, (2) repartir el capital de forma equilibrada entre clústeres, o (3) fijar un techo de concentración por grupo.

### Pesos por clúster (`1/K` + inverso de la varianza)

Para asignar el presupuesto de capital sin concentrar dinero en un bloque con muchos nombres, asignamos **$1/K$** a cada grupo y, dentro de cada grupo, damos más peso al activo menos volátil:

$$
w_i = \frac{1}{K} \cdot \frac{1/\sigma_i^2}{\sum_{j \in C(i)} 1/\sigma_j^2}
$$ (eq-pesos-cluster)

donde:

- $K$: número de grupos (clústeres).
- $C(i)$: conjunto de activos que pertenecen al mismo grupo que el activo $i$.
- $\sigma_i^2$: varianza histórica del activo $i$ (estimada únicamente en el periodo pasado, para evitar *leakage*).
- $w_i$: peso final del activo $i$ en el portafolio. La suma de $w_i$ dentro de cada grupo es exactamente $1/K$, y la suma total es $1$.

### Razón de diversificación (DR)

Choueifaty y Coignard {cite:p}`choueifaty2008` propusieron comparar la suma ponderada de riesgos individuales contra el riesgo real del portafolio:

$$
\text{DR}(w) = \frac{w^\top \sigma}{\sqrt{w^\top \Sigma w}}
$$ (eq-dr)

donde:

- $\sigma$: vector de volatilidades individuales de cada activo.
- $w^\top \sigma$: volatilidad que tendría el portafolio si todos los activos estuvieran perfectamente correlacionados ($\rho = 1$).
- $\sqrt{w^\top \Sigma w}$: volatilidad real del portafolio $\sigma_p$.

Un valor $\text{DR} = 1$ indica que no hubo cancelación de riesgo; $\text{DR} > 1$ refleja un beneficio real de diversificación. No obstante, un DR alto debe leerse siempre junto al retorno, los costos de transacción y la estabilidad.

## Seguimiento: la foto y la película

Un agrupamiento es una **foto** del pasado; el mercado es una **película**. En periodos de estrés financiero, las correlaciones entre acciones tienden a subir y los grupos separados pueden fundirse en un solo bloque de riesgo {cite:p}`longin2001`.

Para vigilarlo, dividimos la historia en dos tramos (regla de oro contra *leakage*): **Año 1** para estimar correlaciones, grupos y pesos, y **Año 2** para evaluar desempeño y estabilidad fuera de muestra. Con ventanas móviles (por ejemplo, 126 días hábiles avanzando cada 21 días), medimos:

- **ARI frente al Año 1:** si cae por debajo de `0.50`, la estructura dejó de parecerse a la base.
- **Migraciones:** si un activo se correlaciona más con otro grupo que con el suyo.
- **Cohesión interna y razón de volatilidad:** detectar activos que pierden cohesión o disparan su riesgo.

## Reglas de decisión iniciales

El modelo no elimina el juicio del comité: lo vuelve **auditable**. Una regla operativa útil tiene cinco ingredientes: **condición (SI) → acción (ENTONCES)**, **umbral medible**, **responsable nombrado** y **fecha de revisión**.

:::{table} Conjunto mínimo de reglas iniciales (R0–R4)
:label: tbl-reglas-r0-r4

| Código | Condición (SI) | Acción (ENTONCES) |
|---|---|---|
| **R0** | ARI promedio entre ventanas `< 0.50` | Reestimar toda la segmentación |
| **R1** | El activo migró (se correlaciona más con otro grupo) | Revisar clasificación y peso |
| **R2** | Correlación promedio con su grupo `< 0.30` | Alerta: perdió cohesión |
| **R3** | Volatilidad reciente `> 1.5 ×` la del Año 1 | Reducir o revisar exposición |
| **R4** | Peso del grupo se desvía `> 5 pp` de `1/K` | Rebalancear el grupo |
:::

:::{warning} Cuatro trampas al fijar reglas
- Elegir el umbral *después* de ver el resultado (sobreajuste).
- Dejar una regla sin responsable ni fecha de revisión.
- Reaccionar con cambios drásticos ante una señal débil o transitoria.
- Ignorar costos de operación, liquidez y restricciones regulatorias.
:::

## Ejemplo resuelto: cuatro activos en dos grupos

Tenemos cuatro activos en dos grupos ($K = 2$): tres cíclicos (`A, B, C`) con volatilidad anual de `20 %` cada uno ($\sigma^2 = 0.04$), y un bono refugio (`D`) con volatilidad de `10 %` ($\sigma^2 = 0.01$). Supón que la correlación dentro de los cíclicos es `1` (caso extremo ilustrativo) y la correlación entre cualquier cíclico y `D` es `0`.

**Paso 1. Pesos iguales ($w_i = 0.25$ para cada activo).**
- El grupo cíclico concentra **$75\%$** del capital ($3 \times 0.25$); el refugio, **$25\%$**.
- Varianza ([](#eq-var-port)): $\sigma_p^2 = (0.75 \times 0.20)^2 + (0.25 \times 0.10)^2 = 0.0225 + 0.000625 = 0.023125 \Rightarrow \sigma_p = \mathbf{15.21\%}$.
- Volatilidad ponderada individual: $w^\top \sigma = 0.75(0.20) + 0.25(0.10) = 17.50\%$.
- Razón de diversificación ([](#eq-dr)): $\text{DR} = 17.50 / 15.21 = \mathbf{1.15}$.

**Paso 2. Pesos por clúster ([](#eq-pesos-cluster), $1/K = 0.50$).**
- Cada grupo recibe **$50\%$**. Dentro de los cíclicos (varianzas iguales): $w_A = w_B = w_C = 0.50/3 = 16.67\%$. El refugio recibe $w_D = 50.0\%$.
- Varianza: $\sigma_p^2 = (0.50 \times 0.20)^2 + (0.50 \times 0.10)^2 = 0.0100 + 0.0025 = 0.0125 \Rightarrow \sigma_p = \mathbf{11.18\%}$.
- Volatilidad ponderada individual: $w^\top \sigma = 0.50(0.20) + 0.50(0.10) = 15.00\%$.
- Razón de diversificación: $\text{DR} = 15.00 / 11.18 = \mathbf{1.34}$.

Al eliminar la concentración oculta (de 75 % a 50 %), la volatilidad baja más de 4 puntos porcentuales y la razón de diversificación sube de `1.15` a `1.34`.

## Laboratorio en Python

Usamos el panel **simulado** de **20 activos** a dos años (504 días hábiles: Año 1 para estimar y Año 2 para evaluar fuera de muestra) guardado en `datos/activos_20_retornos_simulados.csv`, inspirado en el laboratorio de clase (6 sectores + oro `GLD` + bonos `TLT` e `IEF`).

**1. Año 1: de correlación a distancia, dendrograma de Ward y elección de $K$.** Observa que pasamos `squareform(d_mat)` (distancia condensada) a `linkage`, nunca la matriz de correlación.

```python
import numpy as np
import pandas as pd
from scipy.spatial.distance import squareform
from scipy.cluster.hierarchy import linkage, fcluster
from sklearn.metrics import silhouette_score, adjusted_rand_score

rend = pd.read_csv("../datos/activos_20_retornos_simulados.csv", parse_dates=["Date"]).set_index("Date")
rend_1, rend_2 = rend.iloc[:252], rend.iloc[252:]

corr_1 = rend_1.corr()
d_mat = np.sqrt(np.clip(2.0 * (1.0 - corr_1.values), 0.0, 4.0))
np.fill_diagonal(d_mat, 0.0)
Z = linkage(squareform(d_mat), method="ward")

for k_p in range(2, 8):
    etq = fcluster(Z, k_p, criterion="maxclust")
    sil = silhouette_score(d_mat, etq, metric="precomputed")
    print(f"k={k_p}: silueta={sil:.3f}, tamaños={dict(zip(*np.unique(etq, return_counts=True)))}")

K = 4
grupos = pd.Series(fcluster(Z, K, criterion="maxclust"), index=rend.columns, name="grupo")
print("\nAsignación de grupos (K=4, Año 1):")
for g in range(1, K + 1):
    print(f"  G{g} ({(grupos == g).sum()}): {', '.join(grupos[grupos == g].index.tolist())}")
```

```text
k=2: silueta=0.204, tamaños={np.int32(1): np.int64(9), np.int32(2): np.int64(11)}
k=3: silueta=0.271, tamaños={np.int32(1): np.int64(9), np.int32(2): np.int64(4), np.int32(3): np.int64(7)}
k=4: silueta=0.337, tamaños={np.int32(1): np.int64(9), np.int32(2): np.int64(4), np.int32(3): np.int64(3), np.int32(4): np.int64(4)}
k=5: silueta=0.292, tamaños={np.int32(1): np.int64(9), np.int32(2): np.int64(3), np.int32(3): np.int64(1), np.int32(4): np.int64(3), np.int32(5): np.int64(4)}
k=6: silueta=0.243, tamaños={np.int32(1): np.int64(9), np.int32(2): np.int64(3), np.int32(3): np.int64(1), np.int32(4): np.int64(3), np.int32(5): np.int64(3), np.int32(6): np.int64(1)}
k=7: silueta=0.242, tamaños={np.int32(1): np.int64(9), np.int32(2): np.int64(2), np.int32(3): np.int64(1), np.int32(4): np.int64(1), np.int32(5): np.int64(3), np.int32(6): np.int64(3), np.int32(7): np.int64(1)}

Asignación de grupos (K=4, Año 1):
  G1 (9): TEC1, TEC2, TEC3, BAN1, BAN2, IND1, IND2, ENE1, ENE2
  G2 (4): SAL1, SAL2, SAL3, SAL4
  G3 (3): GLD, TLT, IEF
  G4 (4): CON1, CON2, CON3, CON4
```

Con datos diarios de rendimientos, siluetas entre `0.15` y `0.35` son habituales. El corte `K=4` maximiza la silueta (`0.337`) y separa limpiamente **cíclicos (G1)**, **salud (G2)**, **refugio (G3)** y **consumo básico (G4)**.

**2. Pesos por clúster frente a pesos iguales (evaluación fuera de muestra en Año 2).**

```python
w_ew = pd.Series(1.0 / rend.shape[1], index=rend.columns)
var_1 = rend_1.var()
w_cl = pd.Series(0.0, index=rend.columns)
for g in range(1, K + 1):
    m = grupos[grupos == g].index
    inv_v = 1.0 / var_1[m]
    w_cl[m] = (1.0 / K) * (inv_v / inv_v.sum())

print("Peso por grupo (pesos iguales vs. por clúster):")
print(pd.DataFrame({
    "n_activos": grupos.value_counts().sort_index(),
    "peso_igual_pct": (w_ew.groupby(grupos).sum() * 100).round(1),
    "peso_cluster_pct": (w_cl.groupby(grupos).sum() * 100).round(1),
}))

def metricas_port(w, r_df):
    rp = r_df @ w
    ret_a, vol_a = rp.mean() * 252, rp.std() * np.sqrt(252)
    curva = np.exp(rp.cumsum())
    dd = (curva / curva.cummax() - 1.0).min()
    cov, sig, wv = r_df.cov().values * 252, r_df.std().values * np.sqrt(252), w.values
    dr = (wv @ sig) / np.sqrt(wv @ cov @ wv)
    return {"ret_anual_pct": round(ret_a * 100, 2), "vol_anual_pct": round(vol_a * 100, 2),
            "sharpe": round(ret_a / vol_a, 2), "max_dd_pct": round(dd * 100, 2), "DR": round(dr, 2)}

print("\nDesempeño fuera de muestra (Año 2):")
print(pd.DataFrame({
    "Pesos iguales": metricas_port(w_ew, rend_2),
    "Por clúster (1/K + 1/σ²)": metricas_port(w_cl, rend_2),
}).T.to_string())
```

```text
Peso por grupo (pesos iguales vs. por clúster):
       n_activos  peso_igual_pct  peso_cluster_pct
grupo                                             
1              9            45.0              25.0
2              4            20.0              25.0
3              3            15.0              25.0
4              4            20.0              25.0

Desempeño fuera de muestra (Año 2):
                          ret_anual_pct  vol_anual_pct  sharpe  max_dd_pct    DR
Pesos iguales                      9.84           9.36    1.05       -9.49  2.02
Por clúster (1/K + 1/σ²)           7.62           7.16    1.06       -7.89  2.31
```

Con pesos iguales, `G1` absorbía **45 %** del portafolio; con pesos por clúster baja a **25 %**, la volatilidad fuera de muestra cae de `9.36 %` a `7.16 %`, la peor caída baja de `−9.49 %` a `−7.89 %` y el DR sube de `2.02` a `2.31`.

**3. Seguimiento ARI en ventanas móviles y ejecución automática de `R0`–`R3`.**

```python
ventanas_ari, fechas_v = [], []
for ini in range(0, len(rend) - 126 + 1, 21):
    sub = rend.iloc[ini:ini + 126]
    d_sub = np.sqrt(np.clip(2.0 * (1.0 - sub.corr().values), 0.0, 4.0))
    np.fill_diagonal(d_sub, 0.0)
    etq_sub = fcluster(linkage(squareform(d_sub), method="ward"), K, criterion="maxclust")
    ventanas_ari.append(adjusted_rand_score(grupos.values, etq_sub))
    fechas_v.append(sub.index[-1])

ari_serie = pd.Series(ventanas_ari, index=fechas_v)
print(f"ARI medio (ventanas móviles 126d): {ari_serie.mean():.3f} | mínimo: {ari_serie.min():.3f} ({ari_serie.idxmin().date()})")

ult = rend.iloc[-126:]
corr_ult, vol_ratio = ult.corr(), ult.std() / rend_1.std()
alertas = []
for t in rend.columns:
    g0 = grupos[t]
    c_in = corr_ult.loc[t, grupos[grupos == g0].index.drop(t)].mean()
    c_out = {g: corr_ult.loc[t, grupos[grupos == g].index].mean() for g in range(1, K + 1) if g != g0}
    g_best = max(c_out, key=c_out.get)
    acts = []
    if c_out[g_best] > c_in: acts.append(f"R1 revisar (más cerca de G{g_best})")
    if c_in < 0.30: acts.append("R2 perdió cohesión")
    if vol_ratio[t] > 1.50: acts.append("R3 reducir exposición")
    if acts:
        alertas.append({"Ticker": t, "grupo": f"G{g0}", "corr_grupo": round(c_in, 2), "razon_vol": round(vol_ratio[t], 2), "accion": "; ".join(acts)})
print("\nAlertas activadas (últimos 126 días):")
print(pd.DataFrame(alertas).to_string(index=False))
```

```text
ARI medio (ventanas móviles 126d): 0.976 | mínimo: 0.848 (2026-10-09)

Alertas activadas (últimos 126 días):
Ticker grupo  corr_grupo  razon_vol                                                                  accion
  TEC3    G1        0.49       1.59                                                   R3 reducir exposición
  ENE2    G1        0.02       1.80 R1 revisar (más cerca de G3); R2 perdió cohesión; R3 reducir exposición
```

Las reglas automáticas detectan exactamente los dos cambios inyectados en el Año 2 simulado: el repunte de volatilidad de `TEC3` (`R3`) y la migración de `ENE2` hacia el bloque refugio (`R1`, `R2` y `R3`).

:::{figure} figuras/cap-09-portafolio-seguimiento.png
:label: fig-cap09-port
:alt: Izquierda: barras comparando concentración por grupo con pesos iguales vs pesos por clúster. Derecha: evolución del ARI en ventanas móviles de 126 días frente al umbral R0 de 0.50.
:width: 100%

Reducción de la concentración oculta en `G1` (izquierda) y seguimiento de la estabilidad temporal con ventanas móviles de 126 días (derecha). Datos simulados.
:::

## Caso: Patrimonial del Bajío

*Caso ficticio con fines didácticos.*

Retoma el escenario de apertura: una asesora patrimonial de León presenta 20 acciones en 10 sectores como «bien diversificadas», pero tras una caída simultánea de 15 emisoras descubre que 3 grupos de correlación explican el movimiento y que **55 % del capital** está en el grupo cíclico.

**Para discutir en equipo:**

1. ¿Diez etiquetas sectoriales garantizan diversificación real? Responde apoyándote en Markowitz {cite:p}`markowitz1952`.
2. Si decides usar pesos por clúster con $K = 3$, ¿cuánto capital queda en el grupo cíclico y qué riesgo asumes si ese grupo tiene solo 2 activos muy volátiles?
3. Si en una crisis el ARI móvil baja a `0.42`, ¿qué dice la regla `R0` y a quién le asignarías el rol de responsable y el plazo de revisión?
4. ¿Un portafolio construido con clústeres siempre supera en rendimiento al de pesos iguales? ¿Por qué el objetivo suele ser **controlar riesgo y concentración** antes que «ganar» un solo año?

## Resumen

- Agrupar por **comovimiento** ($d = \sqrt{2(1-\rho)}$) detecta apuestas ocultas que las etiquetas sectoriales no muestran.
- Los **pesos por clúster** ($1/K$ entre grupos e inverso de la varianza dentro de cada grupo) corrigen la sobreponderación de bloques numerosos.
- La **razón de diversificación (DR)** cuantifica cuánto riesgo se cancela al combinar activos, pero debe leerse con retorno, liquidez y estabilidad.
- Las estimaciones se hacen en un periodo histórico (Año 1) y se evalúan fuera de muestra (Año 2) para evitar *leakage*.
- Las reglas `R0`–`R4` traducen la vigilancia (ARI, migración, cohesión, volatilidad y desvíos de peso) en acciones auditables con responsable y fecha.

## Ejercicios

**9.1.** En un portafolio de 20 activos, 12 son cíclicos, 4 defensivos y 4 refugio ($K = 3$). ¿Qué porcentaje del capital cae en los cíclicos con pesos iguales frente a pesos por clúster?

**9.2.** Un portafolio tiene volatilidad ponderada individual $w^\top \sigma = 16.0\%$ y volatilidad real $\sigma_p = 12.8\%$. Calcula su razón de diversificación $\text{DR}(w)$.

**9.3.** En la tabla de alertas del laboratorio, si cambiamos el umbral de `R2` de `0.30` a `0.50`, ¿qué le ocurriría a `TEC3` (`corr_grupo = 0.49`)? ¿Qué costo operativo tiene volver demasiado estricto un umbral?

**9.4.** Redacta una regla `R4` completa (condición SI, acción ENTONCES, umbral medible, responsable y fecha de revisión) para un comité de inversión mensual.

## Lecturas recomendadas

**Markowitz, H. (1952).** Portfolio Selection. *The Journal of Finance, 7*(1), 77–91. Fundamento del riesgo de portafolio basado en covarianzas.

**Choueifaty, Y., y Coignard, Y. (2008).** Toward Maximum Diversification. *The Journal of Portfolio Management, 35*(1), 40–51. Definición de la razón de diversificación (DR).

**Longin, F., y Solnik, B. (2001).** Extreme Correlation of International Equity Markets. *The Journal of Finance, 56*(2), 649–676. Por qué las correlaciones suben en crisis.

**Mantegna, R. N. (1999).** Hierarchical structure in financial markets. *The European Physical Journal B, 11*, 193–197. Distancia de correlación para mercados financieros.

---

*Elaboración del Mtro. Arturo Emmanuel Sánchez Muñoz, Universidad de Guadalajara, a partir de sus clases, cuadernos y casos. La estructura, la redacción y el código se trabajaron con apoyo de inteligencia artificial.*
