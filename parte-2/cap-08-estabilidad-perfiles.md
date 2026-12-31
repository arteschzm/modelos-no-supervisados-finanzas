---
title: "Cap. 8. Estabilidad y perfiles de grupo"
short_title: "8. Estabilidad y perfiles de grupo"
---

*Tema 2.3 del programa: resampling básico (2.3.1); construcción de perfiles: riesgo, retorno y liquidez (2.3.2).*

## La pregunta financiera

Stephen Brown y William Goetzmann agruparon los rendimientos históricos de cientos de fondos mutuos sin usar la categoría que cada fondo declaraba. Encontraron que los grupos revelados por los datos no siempre coincidían con las etiquetas oficiales y explicaban mejor los rendimientos futuros {cite:p}`brown1997`. Antes de confiar en un hallazgo así, un comité hace una pregunta inevitable: **¿los grupos se repiten si cambiamos un poco los datos?**

K-means siempre entrega $K$ grupos, incluso si los datos son puro ruido. Por eso, la validación interna (como la silueta) no basta: necesitamos comprobar **estabilidad** mediante remuestreo (*resampling*) y traducir cada grupo en un **perfil financiero** claro en riesgo, retorno y liquidez.

:::{admonition} Al terminar este capítulo podrás
:class: tip
- Distinguir entre validación interna, externa y por estabilidad.
- Evaluar la estabilidad de un agrupamiento con *bootstrap*, ARI, índice de Jaccard y matriz de coasignación.
- Construir fichas de perfil de grupo en unidades originales y perfil $z$, incorporando riesgo, retorno y liquidez.
:::

## Tres familias para juzgar una segmentación

| Familia | Pregunta que responde | Medidas típicas | Qué necesita |
|---|---|---|---|
| **Interna** | ¿Los grupos son compactos y separados? | Silueta, inercia | Solo los datos |
| **Externa** | ¿Coinciden con una clasificación conocida? | ARI, pureza | Etiquetas de referencia |
| **Estabilidad** | ¿Reaparecen si perturbamos la muestra? | Jaccard, ARI entre réplicas | *Resampling* |

En finanzas casi nunca hay etiquetas «verdaderas», así que la **estabilidad** es la evidencia más práctica de que un segmento no es un accidente de la muestra.

## Resampling básico y medidas de estabilidad

El procedimiento de estabilidad repite $B$ veces cuatro pasos:

1. **Referencia:** agrupa todos los datos una vez para obtener la partición base.
2. **Perturbar:** genera una réplica ligeramente distinta (lo más estándar es **bootstrap**: muestrear $n$ observaciones con reemplazo {cite:p}`efron1979`, aunque también se usa submuestreo al 80 % sin reemplazo, ruido pequeño o cambio de semillas).
3. **Reagrupar:** corre el mismo método, con la misma $K$ y las mismas variables.
4. **Comparar:** mide el acuerdo *únicamente* sobre las observaciones presentes en ambas particiones.

En una muestra *bootstrap* de tamaño $n$, la probabilidad de que una observación dada aparezca al menos una vez es:

$$
P(\text{aparecer}) = 1 - \left(1 - \frac{1}{n}\right)^n \xrightarrow[n\to\infty]{} 1 - e^{-1} \approx 0.632
$$ (eq-boot-prob)

donde $n$ es el número total de observaciones y $e \approx 2.718$ es la base del logaritmo natural. En promedio, cada réplica contiene alrededor de 63.2 % de observaciones distintas y el resto son duplicados.

### ARI y Jaccard: comparar sin importar el nombre de las etiquetas

En la réplica, el grupo que antes se llamaba «G0» puede recibir la etiqueta «G2». Por eso usamos métricas invariantes a permutaciones:

- **ARI (índice de Rand ajustado)** {cite:p}`hubert1985`: medida **global** que evalúa en qué proporción de pares ambas particiones coinciden, corregida por el acuerdo esperado al azar. Vale $1$ si son idénticas y ronda $0$ si coinciden por azar:

$$
\text{ARI} = \frac{\text{RI} - \mathbb{E}[\text{RI}]}{\max(\text{RI}) - \mathbb{E}[\text{RI}]}
$$ (eq-ari)

- **Índice de Jaccard por grupo** {cite:p}`hennig2007`: medida **local**. Para cada grupo $A$ de la referencia, se busca el grupo $B$ de la réplica con mayor coincidencia:

$$
J(A, B) = \frac{\lvert A \cap B \rvert}{\lvert A \cup B \rvert}
$$ (eq-jaccard)

donde $\lvert A \cap B \rvert$ es el número de observaciones que están en ambos grupos y $\lvert A \cup B \rvert$ el total de observaciones distintas que pertenecen a alguno de los dos. La guía práctica de Hennig {cite:p}`hennig2007` interpreta el Jaccard medio así:

:::{table} Guía práctica para leer el Jaccard medio
:label: tbl-jaccard-hennig

| Jaccard medio | Lectura | Acción sugerida |
|---|---|---|
| `≤ 0.50` | Grupo disuelto | No debe reportarse como segmento real |
| `0.60 – 0.75` | Dudoso | Hay patrón, pero la membresía es incierta |
| `≥ 0.75` | Válido | Estable |
| `≥ 0.85` | Muy estable | Sólido |
:::

Además del promedio, conviene reportar el **percentil 5 (`p5`)** y el **porcentaje de réplicas disueltas** ($J < 0.50$).

### Matriz de coasignación y selección de $K$

Para detectar qué activos o fondos individuales «dudan» entre dos grupos, calculamos la **matriz de coasignación**:

$$
M_{ij} = \frac{\text{veces que } i \text{ y } j \text{ quedaron en el mismo grupo}}{\text{veces que } i \text{ y } j \text{ fueron muestreados juntos}}
$$ (eq-coasig)

Valores cercanos a $1$ o a $0$ reflejan una pertenencia firme; valores cercanos a $0.5$ señalan una observación **frontera**. Al repetir el *resampling* para varios valores de $K$ {cite:p}`benhur2002`, preferimos la $K$ con buen ARI medio y percentil 5 alto — recordando que **estable no significa correcto**: un sesgo sistemático o una división demasiado gruesa ($K=2$) también suelen repetirse.

## Construcción de perfiles: riesgo, retorno y liquidez

Un grupo estable todavía no es una decisión. Un **perfil** es su ficha técnica en lenguaje de comité:

- **Unidades originales:** media para variables simétricas (rendimiento, volatilidad, beta, *max drawdown*) y **mediana** para variables sesgadas (días para liquidar, tamaño en millones de pesos).
- **Eficiencia (razón de Sharpe):**

$$
\text{Sharpe} = \frac{r - r_f}{\sigma}
$$ (eq-sharpe)

donde $r$ es el rendimiento anual del grupo o fondo, $r_f$ la tasa libre de riesgo de referencia y $\sigma$ la volatilidad anual. *(Ojo: un Sharpe alto en fondos alternativos puede esconder prima por iliquidez o volatilidad suavizada.)*

- **Perfil $z$:** promedio por grupo de las variables estandarizadas. Las dimensiones con $\lvert z \rvert \ge 1$ identifican el rasgo distintivo que separa a ese segmento del promedio general.
- **Variables externas:** tamaño, activos administrados o Sharpe (si no se usaron para agrupar) para evitar la **validación circular** (decir que los grupos «difieren en volatilidad» cuando fueron creados justamente con volatilidad).

## Ejemplo resuelto: Jaccard y probabilidad *bootstrap*

Supón un grupo de referencia de cuatro fondos: $A = \{\text{F1, F2, F3, F4}\}$. En una réplica *bootstrap* aparecen los cuatro y el grupo más parecido resulta ser $B = \{\text{F1, F2, F3, F5}\}$.

- **Intersección:** $A \cap B = \{\text{F1, F2, F3}\}$ → $\lvert A \cap B \rvert = 3$.
- **Unión:** $A \cup B = \{\text{F1, F2, F3, F4, F5}\}$ → $\lvert A \cup B \rvert = 5$.
- **Jaccard ([](#eq-jaccard)):** $J(A, B) = 3/5 = \mathbf{0.60}$ (zona dudosa: habría que revisar `F4` y `F5`).

Si en un universo pequeño de $n = 10$ fondos sacas una muestra *bootstrap* con reemplazo, la probabilidad de que un fondo específico aparezca es ([](#eq-boot-prob)):

$$
1 - \left(1 - \frac{1}{10}\right)^{10} = 1 - 0.9^{10} \approx 1 - 0.349 = \mathbf{0.651} \; (65.1\%)
$$

Ya con $n = 10$ está muy cerca del límite asintótico de $63.2\%$.

## Laboratorio en Python

Reproducimos el ejercicio guiado de clase con **120 fondos simulados** en cuatro estilos ocultos (`Deuda corto plazo`, `Balanceado`, `Renta variable` y `Alternativo`), guardados en `datos/fondos_120_simulados.csv` (`random_state=42`). Las cinco variables para agrupar son `rendimiento`, `volatilidad`, `max_drawdown`, `beta` y `dias_liquidacion`.

**1. Estandarización y partición de referencia (`K = 4`).**

```python
import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score, adjusted_rand_score

fondos = pd.read_csv("../datos/fondos_120_simulados.csv")
variables = ["rendimiento", "volatilidad", "max_drawdown", "beta", "dias_liquidacion"]
X8 = StandardScaler().fit_transform(fondos[variables])

K = 4
km_ref = KMeans(n_clusters=K, n_init=20, random_state=42).fit(X8)
ref = km_ref.labels_
fondos["grupo"] = ref
print("Tamaños por grupo:", dict(zip(*np.unique(ref, return_counts=True))))
print(f"Silueta de referencia (k={K}): {silhouette_score(X8, ref):.3f}")
```

```text
Tamaños por grupo: {np.int32(0): np.int64(24), np.int32(1): np.int64(30), np.int32(2): np.int64(30), np.int32(3): np.int64(36)}
Silueta de referencia (k=4): 0.552
```

*(Los cuatro grupos tienen entre 24 y 36 fondos y la silueta promedio es `0.552`.)*

**2. Remuestreo *bootstrap* ($B = 200$ réplicas): Jaccard, ARI y fondos frontera.**

```python
def jaccard(a, b):
    sa, sb = set(a), set(b)
    return len(sa & sb) / len(sa | sb) if (sa or sb) else 0.0

rng = np.random.default_rng(42)
B, n = 200, len(X8)
aris = np.zeros(B)
jacs = np.zeros((B, K))
juntos = np.zeros((n, n))
ambos = np.zeros((n, n))

for b in range(B):
    idx = rng.choice(n, size=n, replace=True)
    km_b = KMeans(n_clusters=K, n_init=10, random_state=42 + b).fit(X8[idx])
    uniq, pos = np.unique(idx, return_index=True)
    lab_b, ref_b = km_b.labels_[pos], ref[uniq]
    aris[b] = adjusted_rand_score(ref_b, lab_b)
    for c in range(K):
        A = uniq[ref_b == c]
        jacs[b, c] = max(jaccard(A, uniq[lab_b == g]) for g in range(K)) if len(A) else 0.0
    juntos[np.ix_(uniq, uniq)] += (lab_b[:, None] == lab_b[None, :])
    ambos[np.ix_(uniq, uniq)] += 1

coasig = np.divide(juntos, ambos, out=np.zeros_like(juntos), where=ambos > 0)
res_estab = pd.DataFrame({
    "n": [int((ref == c).sum()) for c in range(K)],
    "jaccard_medio": np.round(jacs.mean(axis=0), 3),
    "jaccard_p5": np.round(np.percentile(jacs, 5, axis=0), 3),
    "pct_disuelto": np.round((jacs < 0.5).mean(axis=0) * 100, 1),
}, index=[f"G{c}" for c in range(K)])
print(res_estab)
print(f"\nARI medio: {aris.mean():.3f} | ARI percentil 5: {np.percentile(aris, 5):.3f}")

fondos["estabilidad_ind"] = np.round([
    coasig[i, (ref == ref[i]) & (np.arange(n) != i)].mean() for i in range(n)
], 3)
print("\nFondos con menor estabilidad individual (frontera):")
print(fondos.sort_values("estabilidad_ind").head(4)[["fondo_id", "grupo", "estabilidad_ind", "estilo_real", "volatilidad", "dias_liquidacion"]].to_string(index=False))
```

```text
     n  jaccard_medio  jaccard_p5  pct_disuelto
G0  24          0.928       0.769           0.0
G1  30          1.000       1.000           0.0
G2  30          0.996       0.952           0.0
G3  36          0.944       0.814           0.0

ARI medio: 0.957 | ARI percentil 5: 0.860

Fondos con menor estabilidad individual (frontera):
fondo_id  grupo  estabilidad_ind    estilo_real  volatilidad  dias_liquidacion
    F064      3            0.638 Renta variable        13.25               3.3
    F065      3            0.648 Renta variable        15.12               3.8
    F084      3            0.654 Renta variable        13.80               2.5
    F085      0            0.729 Renta variable        14.35               4.0
```

**3. Estabilidad para elegir $K$ (`k = 2` a `7`).**

```python
filas_k = []
for k_p in range(2, 8):
    ref_k = KMeans(n_clusters=k_p, n_init=20, random_state=42).fit_predict(X8)
    sil_k = silhouette_score(X8, ref_k)
    rng_k = np.random.default_rng(42)
    ari_k = np.zeros(80)
    for b in range(80):
        idx = rng_k.choice(n, size=n, replace=True)
        lab_b = KMeans(n_clusters=k_p, n_init=10, random_state=42 + b).fit_predict(X8[idx])
        uniq, pos = np.unique(idx, return_index=True)
        ari_k[b] = adjusted_rand_score(ref_k[uniq], lab_b[pos])
    filas_k.append({"k": k_p, "ARI_medio": round(ari_k.mean(), 3), "ARI_p5": round(np.percentile(ari_k, 5), 3), "silueta": round(sil_k, 3)})
print(pd.DataFrame(filas_k).to_string(index=False))
```

```text
 k  ARI_medio  ARI_p5  silueta
 2      0.954   0.959    0.518
 3      0.943   0.493    0.547
 4      0.956   0.851    0.552
 5      0.927   0.799    0.534
 6      0.879   0.732    0.490
 7      0.833   0.717    0.497
```

Fíjate por qué conviene mirar **`ARI_p5`** además del promedio: `k=3` presume una media alta (`0.943`), pero en el 5 % peor de las réplicas cae a `0.493`. En cambio, `k=4` lidera silueta (`0.552`), ARI medio (`0.956`) y mantiene `ARI_p5 = 0.851`.

**4. Perfiles en unidades originales, perfil $z$ y auditoría contra el estilo oculto.**

```python
fondos["sharpe"] = (fondos["rendimiento"] - 6.5) / fondos["volatilidad"]
perfil8 = fondos.groupby("grupo").agg(
    n=("rendimiento", "size"), rend=("rendimiento", "mean"), vol=("volatilidad", "mean"),
    dd=("max_drawdown", "mean"), beta=("beta", "mean"),
    dias_mediana=("dias_liquidacion", "median"), sharpe=("sharpe", "mean"),
    activos_mediana=("activos_mdp", "median"),
).round(2)
print("Perfil en unidades originales:\n", perfil8.to_string())

perfil_z8 = pd.DataFrame(X8, columns=variables).groupby(ref).mean().round(2)
print("\nPerfil z:\n", perfil_z8.to_string())

print("\nAuditoría contra estilo oculto:\n", pd.crosstab(fondos["grupo"], fondos["estilo_real"]))
print(f"ARI contra estilo real: {adjusted_rand_score(fondos['estilo_real'], fondos['grupo']):.3f}")
```

```text
Perfil en unidades originales:
        n   rend    vol     dd  beta  dias_mediana  sharpe  activos_mediana
grupo                                                                      
0      24  11.74  14.96 -25.12  0.95           2.9    0.36          3170.20
1      30   7.04   1.45  -2.45  0.05           1.0    0.39          3170.95
2      30  10.24   9.04 -14.53  0.35          44.8    0.42          2059.85
3      36   9.42  10.09 -16.38  0.65           2.4    0.31          2980.15

Perfil z:
   rendimiento  volatilidad  max_drawdown  beta  dias_liquidacion
0         1.13         1.29         -1.33  1.36             -0.50
1        -1.24        -1.47          1.42 -1.27             -0.59
2         0.38         0.08         -0.04 -0.40              1.62
3        -0.04         0.30         -0.27  0.48             -0.52

Auditoría contra estilo oculto:
estilo_real  Alternativo  Balanceado  Deuda corto plazo  Renta variable
grupo                                                                  
0                      0           0                  0              24
1                      0           0                 30               0
2                     30           0                  0               0
3                      0          30                  0               6
ARI contra estilo real: 0.878
```

El perfil `G2` (`Alternativos ilíquidos`) tiene el mayor **Sharpe** (`0.42`), pero tarda **44.8 días** (mediana) en liquidarse: una prima clara por iliquidez. Y la auditoría demuestra la regla de oro: **seis fondos de renta variable caen en `G3` de forma repetida y estable** (ARI real = `0.878`). Un error sistemático puede tener un Jaccard alto.

:::{figure} figuras/cap-08-estabilidad-perfiles.png
:label: fig-cap08-estab
:alt: Izquierda: curvas de ARI medio, ARI percentil 5 y silueta para k de 2 a 7. Derecha: mapa de volatilidad contra rendimiento donde el tamaño del círculo representa los días para liquidar y los círculos negros señalan los fondos frontera.
:width: 100%

Estabilidad por *bootstrap* (izquierda) y mapa riesgo–retorno–liquidez de los 120 fondos simulados (derecha). Sin la variable de liquidez, `G2` y `G3` se enciman.
:::

## Caso: estilos declarados frente a estilos revelados

*Basado en el planteamiento clásico de Brown y Goetzmann {cite:p}`brown1997`.*

Imagina que presentas al Comité de Inversión la tabla de cuatro perfiles anterior (`G0` Renta variable, `G1` Deuda líquida, `G2` Alternativos ilíquidos, `G3` Mixtos/balanceados). Un director propone comercializar `G2` como «el grupo de mejor relación rendimiento-riesgo» porque tiene el Sharpe más alto (`0.42`).

**Para discutir en equipo:**

1. ¿Qué argumento de liquidez frena esa propuesta comercial para clientes que piden reembolsos a 48 horas?
2. En la tabla de estabilidad, `G3` tiene Jaccard `0.944` y `0 %` de disolución; sin embargo, absorbe 6 fondos de renta variable. ¿Cómo explicarías al comité que «estable no es lo mismo que correcto»?
3. ¿Por qué conviene reportar la **mediana** de `dias_liquidacion` y `activos_mdp` en lugar de la media?
4. Si quitaras `dias_liquidacion` del agrupamiento, ¿qué grupos sospechas que se fusionarían y cómo cambiaría `K`?

## Resumen

- Validar por estabilidad (*resampling*) verifica si los grupos sobreviven a pequeñas perturbaciones de la muestra.
- En *bootstrap*, cada réplica conserva alrededor de 63.2 % de observaciones únicas; el acuerdo se mide con **ARI** (global) y **Jaccard** (por grupo).
- Reporta media, **percentil 5** y **% disuelto** ($J < 0.50$); identifica las observaciones frontera mediante la matriz de coasignación.
- Un perfil completo combina riesgo, retorno y liquidez en unidades originales (con medianas para variables sesgadas), perfil $z$ y variables externas.
- La estabilidad es necesaria, pero no suficiente: un agrupamiento erróneo también puede ser estable.

## Ejercicios

**8.1.** Dos grupos tienen $A = \{\text{E1, E2, E3, E4, E5}\}$ y $B = \{\text{E1, E2, E3, E6}\}$. Calcula el índice de Jaccard $J(A, B)$ y clasifícalo según la escala de Hennig {cite:p}`hennig2007`.

**8.2.** Calcula la probabilidad de que un fondo aparezca en una muestra *bootstrap* cuando $n = 20$. Compárala con el límite $1 - e^{-1}$.

**8.3.** Un fondo gana 11.2 % anual con volatilidad de 14.0 %, mientras la tasa libre de riesgo es 7.0 %. Calcula su razón de Sharpe. ¿Bastaría ese número para compararlo con un fondo alternativo que tarda 45 días en liquidarse?

**8.4.** Explica en tres renglones por qué comparar directamente `km_ref.labels_ == km_boot.labels_` es un error metodológico.

## Lecturas recomendadas

**Brown, S. J., y Goetzmann, W. N. (1997).** Mutual fund styles. *Journal of Financial Economics, 43*(3), 373–399. Aplicación clásica de clustering para descubrir estilos reales en fondos.

**Hennig, C. (2007).** Cluster-wise assessment of cluster stability. *Computational Statistics & Data Analysis, 52*(1), 258–271. Escala práctica de Jaccard por grupo.

**Hubert, L., y Arabie, P. (1985).** Comparing partitions. *Journal of Classification, 2*, 193–218. Definición del índice de Rand ajustado (ARI).

**Efron, B. (1979).** Bootstrap methods: Another look at the jackknife. *The Annals of Statistics, 7*(1), 1–26. Fundamento del remuestreo *bootstrap*.

---

*Elaboración del Mtro. Arturo Emmanuel Sánchez Muñoz, Universidad de Guadalajara, a partir de sus clases, cuadernos y casos. La estructura, la redacción y el código se trabajaron con apoyo de inteligencia artificial.*
