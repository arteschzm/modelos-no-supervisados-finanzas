---
title: "Cap. 11. PCA para finanzas"
short_title: "11. PCA para finanzas"
---

*Tema 3.1 del programa: varianza explicada y loadings (3.1.1); proyección y uso interpretativo (3.1.2).*

## La pregunta financiera

Un portafolio tiene **12 emisoras** de cuatro sectores distintos (financieras, aeropuertos, materiales y consumo) con `66` correlaciones distintas entre sí ($\frac{12 \times 11}{2}$). El comité de riesgos pide resumir todo en una sola página: *¿cuántos factores mueven realmente el portafolio, qué tan diversificado está de verdad y qué días se comportaron «raro»?* **¿Si tienes 12 acciones, tienes 12 fuentes de riesgo?**

El **Análisis de Componentes Principales (PCA)** gira los ejes del espacio de datos hacia las direcciones donde más varían los rendimientos {cite:p}`jolliffe2016,james2021`. Permite pasar de decenas de series correlacionadas a unos pocos **factores ortogonales** con nombre económico.

:::{admonition} Al terminar este capítulo podrás
:class: tip
- Explicar qué son los eigenvalores, eigenvectores, varianza explicada y *loadings* en PCA.
- Elegir cuántos componentes conservar usando codo (*scree plot*), regla de Kaiser, varianza acumulada e interpretación.
- Proyectar datos en factores, descomponer el riesgo de un portafolio e identificar días atípicos mediante error de reconstrucción.
:::

## La mecánica de PCA en cinco pasos

1. Trabaja con **rendimientos diarios** $r_t = \ln(P_t/P_{t-1})$, nunca con precios crudos.
2. **Estandariza** cada columna ($z_{ij} = (x_{ij} - \mu_j)/\sigma_j$). *(Excepción clásica: curvas de tasas en puntos base.)*
3. Calcula la **matriz de correlación** $C = \frac{1}{n-1} Z^\top Z$ (de tamaño $p \times p$).
4. Obtén sus **eigenvalores** ($\lambda_k$) y **eigenvectores** ($v_k$) resolviendo:

$$
C \cdot v_k = \lambda_k \cdot v_k
$$ (eq-pca-eigen)

donde:

- $C$: matriz de correlación ($p \times p$) de los rendimientos estandarizados.
- $v_k$: **eigenvector** unitario ($\lVert v_k \rVert = 1$) que da la receta o dirección del componente $k$.
- $\lambda_k$: **eigenvalor** que mide cuánta varianza hay en la dirección $v_k$. Con datos estandarizados, $\sum_{k=1}^p \lambda_k = p$ (cada acción aporta 1 unidad de varianza).

5. Ordena de mayor a menor $\lambda_k$, elige $K$ componentes y proyecta.

## Varianza explicada y *loadings*

### Varianza explicada

La fracción de información (varianza total) que captura el componente $k$ es:

$$
\text{VE}_k = \frac{\lambda_k}{\sum_{j=1}^p \lambda_j}
$$ (eq-pca-ve)

Para elegir cuántos componentes $K$ conservar se combinan cuatro criterios:

- **Codo (*scree plot*):** punto donde la caída de $\text{VE}_k$ se aplana.
- **Regla de Kaiser:** conservar los componentes con $\lambda_k > 1$ (aportan más varianza que una acción individual).
- **Umbral acumulado:** `70–80 %` en acciones; más de `95 %` en curvas de tasas.
- **Interpretación:** poder asignar un nombre económico claro a cada factor.

### *Loadings* (cargas) frente a pesos

$$
\ell_{jk} = v_{jk} \sqrt{\lambda_k}
$$ (eq-pca-loading)

donde $v_{jk}$ es el peso de la variable $j$ en el eigenvector $k$, y $\ell_{jk}$ es el **loading** (la correlación entre la acción $j$ y el componente $k$, acotada en $[-1, 1]$). El signo de un eigenvector es arbitrario: $v_k$ y $-v_k$ definen el mismo eje, así que se fija una convención legible (por ejemplo, que el promedio de pesos en PC1 sea positivo).

## Proyección, riesgo de portafolio y límites

Sea $W_K$ la matriz de tamaño $p \times K$ cuyas columnas son los primeros $K$ eigenvectores. La **proyección** (*scores*), la **reconstrucción** y el **error de reconstrucción** del día $i$ son:

$$
T = Z W_K, \qquad \hat{Z} = T W_K^\top, \qquad e_i = \lVert z_i - \hat{z}_i \rVert^2
$$ (eq-pca-proj)

donde:

- $T$: matriz ($n \times K$) de coordenadas diarias en el espacio de factores.
- $\hat{Z}$: aproximación de los datos originales usando solo los $K$ factores.
- $e_i$: energía residual del día $i$ que los $K$ factores no logran explicar; valores muy altos señalan días atípicos o errores de dato.

Además, PCA descompone la varianza de cualquier portafolio con pesos $w$ factor por factor:

$$
\sigma_p^2 \approx \sum_{k=1}^{K} \lambda_k \left(w^\top v_k\right)^2
$$ (eq-pca-riesgo)

donde $w^\top v_k$ mide la exposición neta del portafolio al factor $k$. Un ejemplo clásico en renta fija es Litterman y Scheinkman {cite:p}`litterman1991`: apenas tres componentes —**nivel**, **pendiente** y **curvatura**— explican casi toda la variación de una curva de tasas.

:::{warning} Cinco límites que debes reportar al comité
1. **Lineal:** solo capta relaciones en línea recta.
2. **Sensible a atípicos:** un día extremo puede jalar un componente completo.
3. **Depende de la ventana:** los factores cambian entre periodos de calma y crisis.
4. **Signo arbitrario:** $v_k$ y $-v_k$ son matemáticamente equivalentes.
5. **Sin nombre automático:** PCA cuenta los factores; el nombre económico lo pone el analista.
:::

## Ejemplo resuelto: dos acciones estandarizadas

Supón dos acciones estandarizadas con correlación $\rho = 0.60$:

$$
C = \begin{pmatrix} 1.0 & 0.6 \\ 0.6 & 1.0 \end{pmatrix}
$$

- **Eigenvalores:** $\lambda_1 = 1 + \rho = \mathbf{1.60}$ y $\lambda_2 = 1 - \rho = \mathbf{0.40}$ (suma = $2.00 = p$).
- **Varianza explicada ([](#eq-pca-ve)):** $\text{VE}_1 = 1.60/2 = \mathbf{80.0\%}$ (factor común «mercado») y $\text{VE}_2 = 0.40/2 = \mathbf{20.0\%}$ (factor «diferencia entre ambas»).
- **Eigenvectores unitarios:** $v_1 = (0.707, 0.707)^\top$ y $v_2 = (0.707, -0.707)^\top$.
- **Loadings ([](#eq-pca-loading)):** en PC1, $\ell_{11} = \ell_{21} = 0.707\sqrt{1.60} = \mathbf{0.894}$ (correlación muy alta de ambas acciones con el factor mercado).

## Laboratorio en Python

Usamos el panel **simulado** `datos/bmv_12_retornos_simulados.csv`: 12 emisoras ficticias de cuatro sectores (`FIN`, `AER`, `MAT`, `CON`, tres por sector) durante 1,000 días hábiles, con un choque idiosincrático plantado en `AER3`.

**1. PCA «a mano» frente a `scikit-learn` y varianza explicada.**

```python
import numpy as np, pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

rend = pd.read_csv("../datos/bmv_12_retornos_simulados.csv", parse_dates=["Date"]).set_index("Date")
Z = StandardScaler().fit_transform(rend)
n, p = Z.shape
C = (Z.T @ Z) / (n - 1)
eigval, eigvec = np.linalg.eigh(C)
orden = np.argsort(eigval)[::-1]
eigval, eigvec = eigval[orden], eigvec[:, orden]

pca = PCA().fit(Z)
print("Coincide PCA manual con sklearn:", np.allclose(pca.explained_variance_, eigval, atol=1e-4))
ve = pca.explained_variance_ratio_ * 100
ve_acum = np.cumsum(ve)
tabla_ve = pd.DataFrame({
    "PC": [f"PC{i}" for i in range(1, p + 1)],
    "eigenvalor": np.round(pca.explained_variance_, 3),
    "var_pct": np.round(ve, 2),
    "acum_pct": np.round(ve_acum, 2),
})
print(tabla_ve.head(6).to_string(index=False))
print(f"K_kaiser (λ>1): {(pca.explained_variance_ > 1).sum()} | K_80%: {int(np.argmax(ve_acum >= 80) + 1)}")
```

```text
Coincide PCA manual con sklearn: True
 PC  eigenvalor  var_pct  acum_pct
PC1       5.197    43.26     43.26
PC2       1.589    13.23     56.49
PC3       1.541    12.83     69.32
PC4       1.444    12.02     81.34
PC5       0.329     2.74     84.07
PC6       0.316     2.63     86.70
K_kaiser (λ>1): 4 | K_80%: 4
```

**2. *Loadings* para nombrar los cuatro factores.**

```python
V = pca.components_.T.copy()
if V[:, 0].sum() < 0:
    V[:, 0] *= -1
loadings = V * np.sqrt(pca.explained_variance_)
L = pd.DataFrame(loadings[:, :4], index=rend.columns, columns=["PC1", "PC2", "PC3", "PC4"]).round(3)
print(L.to_string())
```

```text
        PC1    PC2    PC3    PC4
FIN1  0.675 -0.161 -0.394  0.446
FIN2  0.682 -0.139 -0.357  0.458
FIN3  0.691 -0.181 -0.362  0.431
AER1  0.645  0.050  0.597  0.186
AER2  0.659  0.084  0.574  0.213
AER3  0.646  0.089  0.573  0.212
MAT1  0.660 -0.421  0.030 -0.440
MAT2  0.680 -0.448 -0.059 -0.409
MAT3  0.658 -0.436  0.010 -0.442
CON1  0.629  0.564 -0.201 -0.246
CON2  0.611  0.570 -0.208 -0.220
CON3  0.657  0.532 -0.161 -0.244
```

Lectura: **PC1** es **mercado** (todas positivas, `0.61`–`0.69`); **PC2** contrasta **consumo defensivo (+) vs. materiales cíclicos (−)**; **PC3** distingue **aeropuertos (+) vs. financieras (−)**; y **PC4** opone **financieras (+) vs. materiales (−)**.

**3. Proyección, riesgo de tres portafolios y día más atípico.**

```python
K = 4
T = Z @ V[:, :K]
print(f"Correlación PC1 vs. índice equiponderado: {np.corrcoef(T[:, 0], rend.mean(axis=1).values)[0, 1]:.4f}")

w_eq = np.ones(p) / p
w_aer = np.array([0.0]*3 + [1/3]*3 + [0.0]*6)
w_lc = np.array([1/3]*3 + [0.0]*6 + [-1/3]*3)
def descomponer(w):
    c = pca.explained_variance_[:K] * ((w @ V[:, :K])**2)
    return np.round(100 * c / c.sum(), 1)
print("\n% varianza explicada (primeros 4 PCs):")
print(pd.DataFrame({"Equiponderado": descomponer(w_eq), "Solo_Aerop": descomponer(w_aer), "LargoFin_CortoCon": descomponer(w_lc)}, index=["PC1","PC2","PC3","PC4"]).to_string())

Z_hat = T @ V[:, :K].T
err = pd.Series(((Z - Z_hat)**2).sum(axis=1), index=rend.index)
print(f"\nDía con mayor error de reconstrucción: {err.idxmax().date()} (error={err.max():.2f})")
```

```text
Correlación PC1 vs. índice equiponderado: 0.9975

% varianza explicada (primeros 4 PCs):
     Equiponderado  Solo_Aerop  LargoFin_CortoCon
PC1          100.0        52.3                0.2
PC2            0.0         0.7               50.6
PC3            0.0        41.8                3.2
PC4            0.0         5.1               45.9

Día con mayor error de reconstrucción: 2024-09-09 (error=52.03)
```

El portafolio equiponderado concentra prácticamente todo su riesgo sistemático en **PC1 (mercado)**; la cartera largo financieras / corto consumo neutraliza el mercado (`0.2 %` en PC1) y apuesta por factores sectoriales. El mayor error de reconstrucción (`52.03`) descubre exactamente el choque plantado en `AER3` el `2024-09-09`.

:::{figure} figuras/cap-11-pca-scree-loadings.png
:label: fig-cap11-pca
:alt: Izquierda: scree plot con varianza explicada individual y acumulada de los 12 componentes. Derecha: mapa de calor de loadings de los primeros 4 componentes principales.
:width: 100%

Varianza explicada (*scree plot*) y mapa de calor de *loadings* para las 12 emisoras simuladas. Los cuatro primeros factores explican **81.3 %** de la varianza total.
:::

## Caso: Casa de Bolsa Occidente

*Caso ficticio con fines didácticos.*

Daniela Ruvalcaba presenta los resultados anteriores al comité de riesgos en Guadalajara. Un consejero pregunta: «Si solo necesito 4 factores para explicar el 81.3 % del riesgo, ¿significa que puedo vender 8 de las 12 acciones y quedarme igual?»

**Para discutir en equipo:**

1. ¿Cuántos factores hay en el portafolio según Kaiser, codo y umbral del 80 %?
2. ¿Por qué tener 12 acciones equiponderadas *no* elimina el riesgo de mercado (PC1)?
3. ¿Qué diferencia hay entre una acción con carga negativa en PC2 y un error de dato en `AER3`?
4. ¿Cómo responderías al consejero sobre vender 8 de las 12 acciones?

## Resumen

- PCA transforma $p$ variables correlacionadas en componentes ortogonales ordenados por varianza explicada ($\lambda_k$).
- Para elegir $K$ se combinan *scree plot*, regla de Kaiser ($\lambda > 1$), varianza acumulada y sentido económico.
- Los *loadings* ($\ell_{jk} = v_{jk}\sqrt{\lambda_k}$) permiten nombrar cada componente.
- La proyección $T = Z W_K$ reduce dimensiones, descompone riesgo de portafolio y detecta días atípicos mediante el error de reconstrucción.
- PCA es lineal, sensible a atípicos y dependiente de la ventana: sus hallazgos requieren validación e interpretación económica.

## Ejercicios

**11.1.** En un PCA estandarizado sobre 12 acciones, el primer componente tiene eigenvalor $\lambda_1 = 5.0$. ¿Qué porcentaje de la varianza total explica?

**11.2.** Con una matriz de correlación de $2 \times 2$ con $\rho = 0.80$, calcula $\lambda_1, \lambda_2$, $\text{VE}_1$ y el *loading* $\ell_{11}$.

**11.3.** En el laboratorio, ¿por qué el portafolio `LargoFin_CortoCon` tiene solo `0.2 %` de su varianza en `PC1`?

**11.4.** Explica en tres renglones por qué no debemos hacer PCA sobre precios en dólares/pesos sin convertirlos primero a rendimientos y estandarizarlos.

## Lecturas recomendadas

**Jolliffe, I. T., y Cadima, J. (2016).** Principal component analysis: a review and recent developments. *Philosophical Transactions of the Royal Society A, 374*(2065), 20150202. Revisión moderna y clara de PCA.

**Litterman, R., y Scheinkman, J. (1991).** Common Factors Affecting Bond Returns. *The Journal of Fixed Income, 1*(1), 54–61. Aplicación clásica a la curva de tasas (nivel, pendiente y curvatura).

**James, G., Witten, D., Hastie, T., y Tibshirani, R. (2021).** *An Introduction to Statistical Learning: with Applications in R* (2.ª ed.). Springer. Sección 12.2, PCA paso a paso.

---

*Elaboración del Mtro. Arturo Emmanuel Sánchez Muñoz, Universidad de Guadalajara, a partir de sus clases, cuadernos y casos. La estructura, la redacción y el código se trabajaron con apoyo de inteligencia artificial.*
