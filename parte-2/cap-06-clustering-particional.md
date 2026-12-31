---
title: "Cap. 6. K-means, K-medoids y selección de K"
short_title: "6. K-means, K-medoids y selección de K"
---

*Tema 2.1 del programa: K-means y K-medoids (2.1.1); selección de K: codo y silueta (2.1.2).*

## La pregunta financiera

Un banco segmenta a 5,000 clientes con K-means para diseñar estrategias comerciales diferenciadas. Un solo cliente tiene un patrimonio **100 veces mayor** que el resto del panel. El centroide de su grupo se desplaza hacia él y ese grupo deja de representar a los demás clientes. Además, alguien eligió $K = 4$ «porque suena bien». **¿Cuántos perfiles de riesgo hay, y quién representa a cada uno?**

En el clustering particional dividimos el conjunto en $K$ grupos no traslapados: cada observación pertenece exactamente a un grupo. La calidad del resultado depende de dos decisiones: **cómo definimos el centro de cada grupo** y **con qué evidencia elegimos $K$**.

:::{admonition} Al terminar este capítulo podrás
:class: tip
- Explicar la diferencia entre K-means (centroides) y K-medoids/PAM (medoides) e implementarlos en Python.
- Calcular a mano la inercia, el costo de K-medoids y el coeficiente de silueta en ejemplos pequeños.
- Justificar el número de grupos $K$ combinando el método del codo, la silueta y el sentido financiero.
:::

## K-means y K-medoids (PAM)

A diferencia del [clustering jerárquico](cap-07-clustering-jerarquico.md), los métodos particionales no construyen un árbol: piden fijar $K$ de antemano y optimizan directamente una función de costo {cite:p}`hastie2009,james2021`.

### K-means: grupos alrededor de un promedio

El algoritmo K-means alterna dos pasos tras elegir $K$ centroides iniciales (habitualmente con `k-means++`): asignar cada observación al centroide más cercano y recalcular cada centroide como el promedio de sus miembros. Minimiza la **inercia** o suma de distancias cuadradas dentro de cada grupo (*WCSS*, por sus siglas en inglés):

$$
\text{WCSS} = \sum_{g=1}^{K} \sum_{i \in C_g} \lVert x_i - \mu_g \rVert^2
$$ (eq-wcss)

donde:

- $K$: número de grupos definido de antemano.
- $C_g$: conjunto de observaciones asignadas al grupo $g$.
- $x_i$: vector de variables estandarizadas de la observación $i$.
- $\mu_g$: centroide (promedio) del grupo $g$; suele ser un punto «imaginario» que no coincide con ninguna empresa o cliente real.
- $\lVert x_i - \mu_g \rVert^2$: distancia euclidiana al cuadrado entre la observación $i$ y el centro de su grupo.

Como minimiza **cuadrados**, un solo valor extremo (como el cliente de patrimonio $100\times$) pesa de forma desproporcionada y arrastra al centroide $\mu_g$.

### K-medoids (PAM): el centro es una observación real

El algoritmo **K-medoids** —cuya implementación clásica es **PAM** (*Partitioning Around Medoids*, {cite:p}`kaufman1990`)— reemplaza el promedio por un **medoide**: una observación real del conjunto de datos que tiene la menor distancia total a los demás integrantes de su grupo. Minimiza:

$$
\text{Costo}(M) = \sum_{i=1}^{n} \min_{m \in M} d(x_i, m)
$$ (eq-pam-costo)

donde:

- $n$: número total de observaciones.
- $M = \{m_1, \dots, m_K\}$: conjunto de $K$ medoides elegidos entre los propios datos.
- $d(x_i, m)$: distancia entre la observación $i$ y el medoide $m$ (puede ser euclidiana, Manhattan, correlación o cualquier disimilitud).

PAM trabaja en dos fases: **BUILD** (elige el primer medoide más central y agrega uno a uno los que más reducen el costo hasta completar $K$) y **SWAP** (prueba intercambiar cada medoide por cada no-medoide y conserva cualquier cambio que reduzca el costo).

:::{table} K-means frente a K-medoids (PAM)
:label: tbl-kmeans-kmedoids

| Dimensión | K-means | K-medoids (PAM) |
|---|---|---|
| Centro del grupo | Centroide: promedio (no existe como dato real) | Medoide: observación real del panel |
| Sensibilidad a atípicos | Alta (minimiza cuadrados) | Baja (minimiza distancias lineales) |
| Métrica de distancia | Euclidiana | Cualquier matriz de disimilitud $D$ |
| Costo computacional | Bajo: $O(n \cdot K \cdot t)$ | Mayor: $O(K(n-K)^2)$ por iteración |
| Lectura financiera | «Activo o cliente promedio» | «Activo o cliente representante real» |
:::

:::{note} Nota complementaria: ¿y DBSCAN?
DBSCAN (*Density-Based Spatial Clustering of Applications with Noise*) **no forma parte del temario oficial** de esta materia, pero suele mencionarse junto a K-means como contraste didáctico (por ejemplo, en el laboratorio introductorio del capítulo 5). A diferencia de K-means y K-medoids, DBSCAN no exige fijar $K$ de antemano: expande grupos donde hay suficientes vecinos dentro de un radio `eps` (al menos `min_samples`) y etiqueta como ruido (`-1`) a las observaciones aisladas.

| Criterio | K-means / K-medoids | DBSCAN (complemento) |
|---|---|---|
| Define $K$ de antemano | Sí | No (usa `eps` y `min_samples`) |
| Forma de grupos | Compactos / esféricos | Arbitraria, por densidad |
| Manejo de atípicos | Los asigna a algún grupo | Los marca como ruido (`-1`) |
:::

## Selección de $K$: método del codo y silueta

### Método del codo

El **método del codo** grafica la inercia (o el costo PAM) contra distintos valores de $K$. A medida que $K$ aumenta, el costo siempre disminuye (con $K = n$ vale cero). Se busca el punto de inflexión —el «codo»— donde agregar otro grupo deja de reducir el costo de forma sustancial. Su límite es que muchas veces el codo es suave y la lectura visual resulta subjetiva.

### Coeficiente de silueta

El **coeficiente de silueta** {cite:p}`rousseeuw1987` asigna una calificación numérica a cada observación $i$ entre $-1$ y $1$:

$$
s(i) = \frac{b(i) - a(i)}{\max\{a(i),\, b(i)\}}
$$ (eq-silueta)

donde:

- $a(i)$: distancia promedio entre la observación $i$ y el resto de los integrantes de su mismo grupo (**cohesión**).
- $b(i)$: menor distancia promedio entre la observación $i$ y los integrantes de cualquier otro grupo vecino (**separación**).
- $s(i)$: silueta de la observación $i$. Cerca de $1$ indica asignación clara; cerca de $0$, frontera ambigua; negativo, la observación estaría mejor en otro grupo. *(Si un grupo tiene un solo elemento, por convención $s(i) = 0$.)*

La escala práctica de Kaufman y Rousseeuw {cite:p}`kaufman1990` para la silueta promedio es:

:::{table} Escala de interpretación de la silueta promedio
:label: tbl-escala-silueta

| Silueta media | Lectura de la estructura |
|---|---|
| `0.71 – 1.00` | Estructura fuerte |
| `0.51 – 0.70` | Estructura razonable |
| `0.26 – 0.50` | Estructura débil (cautela; revisar fronteras) |
| `≤ 0.25` | Sin estructura sustancial |
:::

## Ejemplo resuelto: cinco clientes y un patrimonio extremo

Supón cinco valores de patrimonio (en millones de pesos) y $K = 2$: `x = [1, 2, 3, 4, 100]`.

**Partición A (mala):** $\{1, 2, 3\}$ y $\{4, 100\}$.
- **K-means:** centroides `2.00` y `52.00`. Inercia (WCSS, [](#eq-wcss)):
  $$[(1-2)^2+(2-2)^2+(3-2)^2] + [(4-52)^2+(100-52)^2] = 2 + 4{,}608 = \mathbf{4{,}610.00}$$
- **K-medoids (distancia $|x_i - m|$):** medoides `2` y `4` (costo en $\{4, 100\}$: $96$ con cualquiera). Costo ([](#eq-pam-costo)): $(1+0+1) + (0+96) = \mathbf{98.00}$.

**Partición B (natural):** $\{1, 2, 3, 4\}$ y $\{100\}$.
- **K-means:** centroides `2.50` y `100.00`. Inercia:
  $$[(1-2.5)^2+(2-2.5)^2+(3-2.5)^2+(4-2.5)^2] + 0 = \mathbf{5.00}$$
- **K-medoids:** medoides `2` (o `3`) y `100`. Costo: $(1+0+1+2) + 0 = \mathbf{4.00}$.

**Silueta del cliente `x = 4` en la Partición B:**
- Cohesión: $a(4) = (|4-1| + |4-2| + |4-3|)/3 = (3+2+1)/3 = \mathbf{2.0}$.
- Separación: $b(4) = |4 - 100| = \mathbf{96.0}$.
- Silueta ([](#eq-silueta)): $s(4) = (96 - 2)/\max(2, 96) = 94/96 = \mathbf{0.979}$ (muy bien asignado).

## Laboratorio en Python

Usamos el universo de **10 acciones** visto en clase (`AAPL`, `MSFT`, `NVDA`, `TSLA`, `INTC`, `SONY`, `JPM`, `XOM`, `JNJ`, `KO`, periodo enero–junio de 2026) guardado en `datos/perfil_10_acciones_cap06.csv`, con cinco variables: `ret_anual`, `vol_anual`, `beta`, `max_dd` y `var95`.

*(Implementamos PAM directamente con `numpy` y `scipy` para no depender de paquetes externos como `scikit-learn-extra`.)*

**1. Verificar el ejemplo de cinco patrimonios a mano.**

```python
import numpy as np
import pandas as pd

x = np.array([1.0, 2.0, 3.0, 4.0, 100.0])
for nombre, g1, g2 in [("A: {1,2,3} | {4,100}", x[:3], x[3:]), ("B: {1,2,3,4} | {100}", x[:4], x[4:])]:
    wcss = ((g1 - g1.mean())**2).sum() + ((g2 - g2.mean())**2).sum()
    m1 = min(g1, key=lambda v: np.abs(g1 - v).sum())
    m2 = min(g2, key=lambda v: np.abs(g2 - v).sum())
    costo_pam = np.abs(g1 - m1).sum() + np.abs(g2 - m2).sum()
    print(f"{nombre}: centroides=({g1.mean():.2f}, {g2.mean():.2f}), WCSS={wcss:.2f} | medoides=({m1:.0f}, {m2:.0f}), costo_L1={costo_pam:.2f}")
```

```text
A: {1,2,3} | {4,100}: centroides=(2.00, 52.00), WCSS=4610.00 | medoides=(2, 4), costo_L1=98.00
B: {1,2,3,4} | {100}: centroides=(2.50, 100.00), WCSS=5.00 | medoides=(2, 100), costo_L1=4.00
```

**2. Barrido de $K = 2\dots 6$ con K-medoids (PAM) y K-means.** Estandarizamos con `StandardScaler`, calculamos la matriz de distancias euclidianas `D10` y comparamos el óptimo de PAM contra búsqueda exhaustiva en `k=2`.

```python
from itertools import combinations
from scipy.spatial.distance import pdist, squareform
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score, silhouette_samples

df10 = pd.read_csv("../datos/perfil_10_acciones_cap06.csv")
vars_riesgo = ["ret_anual", "vol_anual", "beta", "max_dd", "var95"]
X10 = StandardScaler().fit_transform(df10[vars_riesgo])
D10 = squareform(pdist(X10, metric="euclidean"))

def pam_costo(D, medoides):
    return float(D[:, medoides].min(axis=1).sum())

def pam(D, k):
    n = D.shape[0]
    meds = [int(np.argmin(D.sum(axis=1)))]  # BUILD inicial
    while len(meds) < k:
        cand = [i for i in range(n) if i not in meds]
        meds.append(min(cand, key=lambda c: pam_costo(D, meds + [c])))
    mejorado = True
    while mejorado:  # SWAP local
        mejorado = False
        costo_act = pam_costo(D, meds)
        for pos in range(k):
            for c in range(n):
                if c in meds:
                    continue
                prueba = meds.copy()
                prueba[pos] = c
                costo_nuevo = pam_costo(D, prueba)
                if costo_nuevo < costo_act - 1e-12:
                    meds, costo_act, mejorado = prueba, costo_nuevo, True
    return meds, np.argmin(D[:, meds], axis=1), pam_costo(D, meds)

def pam_exhaustivo(D, k):
    mejor = min(combinations(range(D.shape[0]), k), key=lambda m: pam_costo(D, list(m)))
    meds = list(mejor)
    return meds, np.argmin(D[:, meds], axis=1), pam_costo(D, meds)

res = []
for k in range(2, 7):
    _, lab, costo = pam(D10, k)
    km = KMeans(n_clusters=k, n_init=20, random_state=42).fit(X10)
    res.append({
        "k": k,
        "pam_costo": round(costo, 2),
        "pam_sil": round(silhouette_score(D10, lab, metric="precomputed"), 3),
        "km_inercia": round(km.inertia_, 2),
        "km_sil": round(silhouette_score(X10, km.labels_), 3),
    })
print(pd.DataFrame(res).to_string(index=False))

m_pam2, l_pam2, c_pam2 = pam(D10, 2)
m_exh2, l_exh2, c_exh2 = pam_exhaustivo(D10, 2)
print(f"\nk=2 PAM:        medoides={[df10.Ticker[i] for i in m_pam2]}, costo={c_pam2:.2f}, sil={silhouette_score(D10, l_pam2, metric='precomputed'):.3f}")
print(f"k=2 Exhaustivo: medoides={[df10.Ticker[i] for i in m_exh2]}, costo={c_exh2:.2f}, sil={silhouette_score(D10, l_exh2, metric='precomputed'):.3f}")
```

```text
 k  pam_costo  pam_sil  km_inercia  km_sil
 2      13.51    0.357       22.18   0.549
 3       8.88    0.392        8.66   0.408
 4       6.41    0.389        5.34   0.389
 5       4.19    0.402        2.73   0.419
 6       2.39    0.496        0.84   0.496

k=2 PAM:        medoides=['JNJ', 'TSLA'], costo=13.51, sil=0.357
k=2 Exhaustivo: medoides=['TSLA', 'JNJ'], costo=13.51, sil=0.357
```

Observa dos lecciones metodológicas clave:
- Aunque aquí PAM alcanzó el óptimo global en `k=2`, es un algoritmo heurístico: en muestras pequeñas conviene comprobar con búsqueda exhaustiva o varios arranques.
- **Costo y silueta son criterios distintos:** en `k=2`, K-means obtiene mayor silueta (`0.549`) aislando a `INTC`, mientras que el menor costo PAM (`13.51`) forma `{JNJ, TSLA}` con silueta `0.357`.

**3. Diagnóstico de silueta individual en $K = 3$ vs. $K = 6$.**

```python
meds6, lab6, _ = pam(D10, 6)
df10["grupo_k6"] = lab6
df10["es_medoide"] = df10.index.isin(meds6)
df10["silueta_k6"] = np.round(silhouette_samples(D10, lab6, metric="precomputed"), 3)
print(df10.sort_values(["grupo_k6", "es_medoide"], ascending=[True, False])[
    ["Ticker", "grupo_k6", "es_medoide", "ret_anual", "vol_anual", "beta", "silueta_k6"]
].to_string(index=False))

_, lab3, _ = pam(D10, 3)
sil3 = silhouette_samples(D10, lab3, metric="precomputed")
print("\nSilueta en k=3 (mínima):", df10.assign(sil3=np.round(sil3, 3)).sort_values("sil3").head(3)[["Ticker", "sil3"]].to_string(index=False))
```

```text
Ticker  grupo_k6  es_medoide  ret_anual  vol_anual  beta  silueta_k6
   JPM         0        True        3.0       24.0  0.72       0.729
  AAPL         0       False       14.0       26.0  0.81       0.694
  TSLA         1        True       -8.0       42.0  1.93       0.315
  NVDA         1       False       12.0       38.0  1.89       0.486
  INTC         2        True      261.0       86.0  2.86       0.000
  MSFT         3        True      -48.0       34.0  0.80       0.736
  SONY         3       False      -53.0       32.0  0.83       0.738
   JNJ         4        True       44.0       19.0 -0.16       0.585
    KO         4       False       36.0       19.0 -0.29       0.673
   XOM         5        True       25.0       30.0 -0.71       0.000

Silueta en k=3 (mínima): Ticker   sil3
   XOM -0.099
  INTC  0.000
  NVDA  0.284
```

En `k=3`, `XOM` recibe silueta negativa (`-0.099`): queda forzada en un grupo que no le corresponde. En `k=6`, ninguna acción tiene silueta negativa y los seis grupos tienen lectura financiera clara (aunque la silueta promedio `0.496` sigue en el borde de la zona débil por tener solo 10 activos).

:::{figure} figuras/cap-06-codo-silueta-pam.png
:label: fig-cap06-pam
:alt: Tres paneles: curva del codo con el costo PAM, silueta promedio comparando PAM y K-means para k de 2 a 6, y mapa riesgo-retorno con los seis medoides señalados con estrella.
:width: 100%

Selección de $K$ y mapa riesgo-retorno en 10 acciones (tabla de clase ene–jun 2026). El modelo usa las 5 variables estandarizadas; el panel derecho proyecta solo volatilidad y rendimiento anual.
:::

## Caso: el comité de riesgos pide seis nombres

*Ejercicio con los datos de la tabla de 10 acciones del laboratorio.*

Un fondo mantiene las 10 acciones en partes iguales al 30 de junio de 2026. El comité de riesgos solo tiene tiempo de revisar **seis posiciones** cada semana y quiere vigilar tanto el riesgo extremo como la cobertura natural del portafolio.

**Para discutir en equipo:**

1. ¿Qué seis activos reportas como representantes y por qué conviene presentar **medoides** en lugar de centroides?
2. ¿Qué grupo(s) actúan como cobertura frente al mercado? Justifica con la `beta`.
3. Si `INTC` revierte su salto extremo del semestre, ¿qué grupo concentra el mayor riesgo de cola?
4. ¿Qué se pierde si el comité reduce la vigilancia a solo tres grupos ($K = 3$)?

## Resumen

- K-means representa cada grupo con un promedio (centroide) y es sensible a valores extremos porque minimiza distancias al cuadrado.
- K-medoids (PAM) elige una observación real (medoide) como representante, admite cualquier distancia y resiste mejor a atípicos.
- El método del codo muestra dónde disminuye la ganancia de agregar grupos, pero su lectura suele ser subjetiva.
- La silueta evalúa cohesión frente a separación en $[-1, 1]$; revisar también la silueta *por observación* descubre activos mal asignados (como `XOM` en `k=3`).
- El $K$ final combina codo, silueta y sentido financiero — nunca se elige un algoritmo o un número de grupos a ciegas.

## Ejercicios

**6.1.** En el ejemplo de cinco patrimonios (`[1, 2, 3, 4, 100]`), calcula a mano el coeficiente de silueta $s(1)$ en la Partición B ($\{1, 2, 3, 4\}$ y $\{100\}$).

**6.2.** Explica en tres renglones por qué un analista que trabaja con **matriz de distancias de correlación** puede aplicar K-medoids directamente, pero no K-means sin transformar primero los datos.

**6.3.** Con la tabla de resultados del laboratorio, calcula la caída porcentual del costo PAM al pasar de `k=2` a `k=3`, de `k=3` a `k=4`, de `k=4` a `k=5` y de `k=5` a `k=6`. ¿Dónde dirías que está el codo?

**6.4.** Un compañero obtiene silueta `0.71` con K-means antes de estandarizar y `0.40` después de estandarizar. ¿Cuál prefieres y por qué?

## Lecturas recomendadas

**Kaufman, L., y Rousseeuw, P. J. (1990).** *Finding Groups in Data: An Introduction to Cluster Analysis*. Wiley. Referencia clásica de PAM y de la escala de interpretación de silueta.

**Rousseeuw, P. J. (1987).** Silhouettes: A graphical aid to the interpretation and validation of cluster analysis. *Journal of Computational and Applied Mathematics, 20*, 53–65. Definición original del coeficiente de silueta.

**James, G., Witten, D., Hastie, T., y Tibshirani, R. (2021).** *An Introduction to Statistical Learning: with Applications in R* (2.ª ed.). Springer. Sección 12.4 sobre K-means y aspectos prácticos de inicialización.

---

*Elaboración del Mtro. Arturo Emmanuel Sánchez Muñoz, Universidad de Guadalajara, a partir de sus clases, cuadernos y casos. La estructura, la redacción y el código se trabajaron con apoyo de inteligencia artificial.*
