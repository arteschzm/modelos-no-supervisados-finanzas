---
title: "Cap. 12. Detección de anomalías, umbrales y costos de error"
short_title: "12. Detección de anomalías"
---

*Tema 3.2 del programa: enfoques: Isolation Forest y One-Class SVM (3.2.1); selección de umbrales y costos de error (3.2.2).*

## La pregunta financiera

FinPago MX, una *fintech* de pagos con tarjeta en Jalisco, procesa miles de transacciones diarias con un equipo de apenas cuatro analistas de riesgo y sin un histórico confiable de etiquetas de fraude. La dirección pide detectar y priorizar los casos sospechosos sin bloquear a cientos de clientes honestos. **¿Qué es una operación inusual y cuánto cuesta equivocarse?**

En detección de anomalías no buscamos dividir todo en grupos equilibrados, sino asignar a cada observación un **puntaje de rareza** y elegir un **umbral de corte** acorde con los costos reales de error y la capacidad del equipo.

:::{admonition} Al terminar este capítulo podrás
:class: tip
- Diferenciar anomalías puntuales, contextuales y colectivas, y comparar Isolation Forest frente a One-Class SVM.
- Explicar por qué los falsos positivos y falsos negativos tienen costos asimétricos en finanzas.
- Seleccionar un umbral de alerta usando costos esperados, percentil o capacidad operativa.
:::

## Tipos de anomalía y dos enfoques no supervisados

Una anomalía es una observación que no se ajusta al patrón esperado. Existen tres tipos:

- **Puntual:** un dato raro por sí mismo (un retiro de \$40,000 en una cuenta que mueve \$500).
- **Contextual:** normal en otro momento, pero raro en este (una compra de \$3,000 a las 3 a. m.).
- **Colectiva:** cada evento es normal, pero la secuencia junta no (diez compras pequeñas en cinco minutos).

### Isolation Forest: aislar con pocos cortes

**Isolation Forest** {cite:p}`liu2008` construye un bosque de árboles aleatorios que parten los datos al azar. Una transacción inusual vive en zonas despejadas y queda aislada en **pocos cortes**. Su puntaje de anomalía es:

$$
s(x, n) = 2^{-\frac{\mathbb{E}[h(x)]}{c(n)}}
$$ (eq-iforest)

donde:

- $h(x)$: número de cortes necesarios para aislar la observación $x$ en un árbol.
- $\mathbb{E}[h(x)]$: promedio de $h(x)$ a través de todos los árboles del bosque.
- $c(n)$: longitud promedio esperada para aislar un dato en una muestra de tamaño $n$ (normalizador).
- $s(x, n)$: puntaje entre $0$ y $1$. Cerca de `1` indica anomalía fuerte; cerca de `0.5` o menos, comportamiento normal. *(En `scikit-learn`, `-iso.score_samples(X)` devuelve valores más altos para los casos más raros.)*

### One-Class SVM: frontera alrededor de lo normal

**One-Class SVM** {cite:p}`scholkopf2001` aprende una frontera cerrada (habitualmente con *kernel* RBF no lineal) que encierra la región donde se concentra la mayoría de los datos «normales». Sus dos hiperparámetros clave son `nu` (cota superior de la fracción de datos de entrenamiento que puede quedar fuera de la frontera) y `gamma` (qué tan ceñida es la curva).

:::{table} Comparación entre Isolation Forest y One-Class SVM
:label: tbl-if-ocsvm

| Criterio | Isolation Forest | One-Class SVM |
|---|---|---|
| Idea central | Lo raro se aísla en pocos cortes | Frontera que encierra lo normal |
| Tolerancia a contaminación | Buena | Baja (prefiere histórico limpio) |
| Escalabilidad | Rápido (miles/millones de filas) | Más lento en muestras grandes |
| Escalado previo | Recomendable | Indispensable |
| Parámetros clave | `n_estimators`, `contamination` | `nu`, `gamma`, `kernel` |
| Uso típico | Fraude, gastos atípicos, auditoría | Detección de novedad sobre base limpia |
:::

### Detección de atípicos frente a detección de novedad

En la práctica bancaria conviene distinguir dos tareas relacionadas pero diferentes:

- **Detección de atípicos (*outlier detection*):** los datos históricos de entrenamiento ya contienen algunas anomalías mezcladas con operaciones normales. La pregunta es: *¿qué datos de esta misma base se alejan del patrón general?* Isolation Forest suele funcionar mejor aquí porque tolera contaminación.
- **Detección de novedad (*novelty detection*):** los datos históricos están limpios (solo contienen comportamiento normal verificado). La pregunta es: *¿esta transacción nueva se parece a lo que ya conocemos?* One-Class SVM encaja mejor cuando se dispone de una base de referencia depurada.

### Por qué transformamos con `log(1 + x)` antes de escalar

Variables como el **monto**, la **distancia en kilómetros** y la **antigüedad de la cuenta** suelen tener colas derechas muy largas: casi todas las compras son de cientos de pesos, pero unas pocas superan los cincuenta mil. Si aplicas `StandardScaler` directamente sobre el monto crudo, esos pocos casos extremos dominan la escala. Al aplicar primero $\ln(1 + x)$ (`np.log1p` en Python, que además admite valores iguales a `0`), las diferencias extremas se comprimen sin perder el orden entre operaciones y los modelos distinguen mejor los patrones sutiles.

## Selección de umbrales y costos de error

Ambos modelos entregan un puntaje continuo, **no una decisión binaria**. Para decidir dónde cortar con umbral $u$, distinguimos dos errores con costos muy distintos:

- **Falso positivo (FP):** alertar una operación legítima (costo de revisión manual y fricción al cliente: $C_{\text{FP}}$).
- **Falso negativo (FN):** dejar pasar un fraude real (pérdida económica directa: $C_{\text{FN}}$).

El costo total esperado en función del umbral $u$ es:

$$
\text{Costo}(u) = \text{FP}(u) \cdot C_{\text{FP}} + \text{FN}(u) \cdot C_{\text{FN}}
$$ (eq-costo-umbral)

donde $\text{FP}(u)$ y $\text{FN}(u)$ son los conteos de cada error al cortar en $u$. Bajo teoría de decisión, conviene alertar si la probabilidad estimada de fraude supera:

$$
p^* = \frac{C_{\text{FP}}}{C_{\text{FP}} + C_{\text{FN}}}
$$ (eq-p-optima)

En la práctica se combinan cuatro criterios para fijar $u$: **percentil** (`contamination` al arrancar sin costos), **costo esperado** (minimizando [](#eq-costo-umbral)), **capacidad humana** (alertas que el equipo sí puede revisar) y **precisión mínima**.

## Ejemplo resuelto: elegir $u$ con costos asimétricos

En el caso base de FinPago MX, revisar una alerta cuesta $C_{\text{FP}} = \$150$ y dejar pasar un fraude cuesta $C_{\text{FN}} = \$8{,}000$.

- **Probabilidad mínima de alerta ([](#eq-p-optima)):**
  $$p^* = \frac{150}{150 + 8{,}000} = \frac{150}{8{,}150} \approx \mathbf{0.0184} \; (1.84\%)$$
- Como el fraude es más de 53 veces más caro que la revisión manual, basta una sospecha cercana a 2 % para que valga la pena revisar.
- Si en un periodo de prueba ocurren **90 fraudes** y no hay modelo ($\text{FP} = 0, \text{FN} = 90$), el costo es $90 \times \$8{,}000 = \mathbf{\$720{,}000}$.
- Si un umbral genera **252 alertas** con **85 verdaderos positivos** ($\text{FP} = 167, \text{FN} = 5$), el costo baja a:
  $$167 \times \$150 + 5 \times \$8{,}000 = \$25{,}050 + \$40{,}000 = \mathbf{\$65{,}050}$$

## Laboratorio en Python

Usamos el archivo **simulado** `datos/finpago_mx_simulado.csv` (`20,000` transacciones: `19,700` normales y `300` fraudes —150 evidentes y 150 camuflados—, etiqueta `es_fraude` **oculta** al entrenamiento). Comprimimos las colas largas con `np.log1p`, separamos 70/30 y ajustamos `StandardScaler` únicamente en entrenamiento (prevención de *leakage*).

**1. Entrenar y comparar Isolation Forest y One-Class SVM.**

```python
import numpy as np, pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import IsolationForest
from sklearn.svm import OneClassSVM
from sklearn.metrics import roc_auc_score, average_precision_score

df = pd.read_csv("../datos/finpago_mx_simulado.csv")
df["log_monto"] = np.log1p(df["monto"])
df["log_dist"] = np.log1p(df["distancia_km"])
df["log_dias"] = np.log1p(df["dias_cuenta"])
feats = ["log_monto", "hora", "log_dist", "tx_24h", "log_dias"]

X_tr, X_te, y_tr, y_te = train_test_split(
    df[feats], df["es_fraude"], test_size=0.30, random_state=42, stratify=df["es_fraude"]
)
scaler = StandardScaler().fit(X_tr)
Z_tr, Z_te = scaler.transform(X_tr), scaler.transform(X_te)

iso = IsolationForest(n_estimators=200, contamination=0.02, random_state=42).fit(Z_tr)
score_iso = -iso.score_samples(Z_te)

rng = np.random.default_rng(42)
idx_svm = rng.choice(len(Z_tr), size=5000, replace=False)
ocsvm = OneClassSVM(kernel="rbf", nu=0.02, gamma="scale").fit(Z_tr[idx_svm])
score_svm = -ocsvm.decision_function(Z_te)

print(f"Prueba: {len(y_te)} transacciones ({y_te.sum()} fraudes, {y_te.mean():.2%})")
print(f"Isolation Forest -> AUC-ROC: {roc_auc_score(y_te, score_iso):.3f} | AUC-PR: {average_precision_score(y_te, score_iso):.3f}")
print(f"One-Class SVM    -> AUC-ROC: {roc_auc_score(y_te, score_svm):.3f} | AUC-PR: {average_precision_score(y_te, score_svm):.3f}")
```

```text
Prueba: 6000 transacciones (90 fraudes, 1.50%)
Isolation Forest -> AUC-ROC: 0.985 | AUC-PR: 0.879
One-Class SVM    -> AUC-ROC: 0.945 | AUC-PR: 0.363
```

En eventos raros (1.5 % fraude), **AUC-PR** (área bajo la curva precisión–sensibilidad) es mucho más exigente e informativa que AUC-ROC: aquí Isolation Forest supera con holgura a One-Class SVM.

**2. Sensibilidad del umbral a tres escenarios de costo.**

```python
def evaluar_costos(y_true, scores, c_fp, c_fn):
    umbrales = np.quantile(scores, np.linspace(0.50, 0.998, 250))
    mejor = None
    for u in umbrales:
        pred = scores >= u
        vp = int((pred & (y_true == 1)).sum())
        fp = int((pred & (y_true == 0)).sum())
        fn = int((~pred & (y_true == 1)).sum())
        costo = fp * c_fp + fn * c_fn
        if mejor is None or costo < mejor["costo"]:
            alertas = vp + fp
            mejor = {
                "umbral": round(float(u), 3), "alertas": alertas, "vp": vp,
                "prec_pct": round(100 * vp / alertas, 1) if alertas else 0.0,
                "sens_pct": round(100 * vp / y_true.sum(), 1), "costo": costo,
            }
    return mejor

print(f"Costo sin modelo (FN={int(y_te.sum())} × $8,000): ${int(y_te.sum()) * 8000:,}")
rows = [dict(escenario=nom, **evaluar_costos(y_te.values, score_iso, cfp, cfn)) for nom, cfp, cfn in [
    ("Revisión cara (FP=$600, FN=$8,000)", 600, 8000),
    ("Base (FP=$150, FN=$8,000)", 150, 8000),
    ("Fraude caro (FP=$150, FN=$20,000)", 150, 20000),
]]
print(pd.DataFrame(rows)[["escenario","umbral","alertas","vp","prec_pct","sens_pct","costo"]].to_string(index=False))
```

```text
Costo sin modelo (FN=90 × $8,000): $720,000
                         escenario  umbral  alertas  vp  prec_pct  sens_pct  costo
Revisión cara (FP=$600, FN=$8,000)   0.587       96  76      79.2      84.4 124000
         Base (FP=$150, FN=$8,000)   0.540      252  85      33.7      94.4  65050
 Fraude caro (FP=$150, FN=$20,000)   0.525      396  87      22.0      96.7 106350
```

:::{figure} figuras/cap-12-anomalias-costo.png
:label: fig-cap12-costo
:alt: Izquierda: histogramas traslapados de puntajes de Isolation Forest para transacciones normales y fraudes. Derecha: curva de costo total en función del umbral u con el mínimo señalado.
:width: 100%

Distribución de puntajes de anomalía (izquierda) y costo esperado en función del umbral $u$ (derecha) en el conjunto de prueba de `FinPago MX` (datos simulados).
:::

## Caso: nuevo canal de comercio electrónico en FinPago MX

*Actividad de clase con cifras ilustrativas.*

FinPago MX abre un canal de comercio electrónico. El fraude promedio sube a **\$12,000** y cada revisión manual sube a **\$250** porque exige llamada telefónica. El equipo sigue siendo de **4 analistas** capaces de revisar hasta **25 casos al día** cada uno (tope total: `100` revisiones diarias).

**Para discutir en equipo:**

1. ¿Cómo se mueve el umbral óptimo cuando suben tanto $C_{\text{FN}}$ como $C_{\text{FP}}$?
2. ¿Qué haces si el umbral de menor costo genera más alertas que la capacidad diaria del equipo?
3. ¿Por qué `StandardScaler` debe ajustarse solo en entrenamiento (`Z_tr`) y aplicarse después a `Z_te`?
4. En qué escenario real preferirías **One-Class SVM** sobre **Isolation Forest**?

## Resumen

- Las anomalías pueden ser puntuales, contextuales o colectivas.
- **Isolation Forest** aísla con cortes aleatorios (rápido y tolerante a ruido); **One-Class SVM** aprende una frontera no lineal (sensible a escala y contaminación).
- Con datos muy desbalanceados (1.5 % fraude), **AUC-PR** refleja mejor el desempeño real que AUC-ROC.
- El umbral $u$ no es una constante técnica: depende de $C_{\text{FP}}$, $C_{\text{FN}}$ y la capacidad operativa del equipo.

## Ejercicios

**12.1.** Con $C_{\text{FP}} = \$250$ y $C_{\text{FN}} = \$12{,}000$, calcula la probabilidad mínima $p^*$ a partir de la cual conviene alertar una transacción ([](#eq-p-optima)).

**12.2.** En un conjunto de prueba con 100 fraudes, el umbral A genera 300 alertas y atrapa 80 fraudes; el umbral B genera 120 alertas y atrapa 60. Con $C_{\text{FP}} = \$150$ y $C_{\text{FN}} = \$8{,}000$, ¿cuál tiene menor costo total?

**12.3.** Explica por qué `OneClassSVM` suele entrenarse sobre una submuestra de 5,000 filas en lugar de las 14,000 completas.

**12.4.** ¿Qué significa `contamination=0.02` en `IsolationForest` y por qué no garantiza que exactamente 2 % de los datos nuevos sean fraude?

## Lecturas recomendadas

**Liu, F. T., Ting, K. M., y Zhou, Z.-H. (2008).** Isolation Forest. *IEEE ICDM '08*, 413–422. Artículo original del algoritmo.

**Schölkopf, B. et al. (2001).** Estimating the Support of a High-Dimensional Distribution. *Neural Computation, 13*(7), 1443–1471. Fundamento de One-Class SVM.

**Documentación de scikit-learn.** *Novelty and Outlier Detection*. [scikit-learn.org/stable/modules/outlier_detection.html](https://scikit-learn.org/stable/modules/outlier_detection.html).

---

*Elaboración del Mtro. Arturo Emmanuel Sánchez Muñoz, Universidad de Guadalajara, a partir de sus clases, cuadernos y casos. La estructura, la redacción y el código se trabajaron con apoyo de inteligencia artificial.*
