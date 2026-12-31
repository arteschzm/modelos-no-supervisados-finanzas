---
title: "Cap. 15. Visualización de grupos y anomalías"
short_title: "15. Visualización de grupos y anomalías"
---

*Tema 4.1 del programa: proyecciones PCA/2D (4.1.1); tablas de métricas por grupo y alerta (4.1.2).*

## La pregunta financiera

El comité de inversión tiene **30 segundos**. Tú tienes **100 acciones × 8 métricas = 800 números**. No puedes dibujar ocho ejes, pero sí puedes construir un mapa bidimensional acompañado de tablas claras. **¿Qué les enseñas para que comprendan los grupos y las anomalías sin engañarse?**

La regla fundamental de este capítulo es sencilla: **el mapa muestra; la tabla prueba**. Un mapa PCA 2D permite ver de un vistazo qué acciones se parecen y cuáles destacan, mientras que las tablas por grupo y por alerta respaldan cada afirmación con números exactos.

:::{admonition} Al terminar este capítulo podrás
:class: tip
- Construir e interpretar un mapa PCA 2D con ejes nombrados por sus *loadings* y su porcentaje de varianza explicada.
- Asignar un canal visual distinto a cada mensaje (posición, color, contorno y etiqueta).
- Elaborar tablas de perfil por grupo y bitácoras de alertas listas para un comité financiero.
:::

## Proyecciones PCA 2D: cómo ver ocho métricas en un plano

Partimos de una matriz estandarizada $Z$ de tamaño $n \times p$ (aquí, $100$ acciones por $8$ métricas: retorno anual, volatilidad anual, Sharpe, *max drawdown*, beta, peor día, log-volumen y pico de volumen). Con los dos primeros componentes principales proyectamos cada acción en $(PC_1, PC_2)$:

$$
PC_k = w_{k1} z_1 + w_{k2} z_2 + \dots + w_{kp} z_p, \qquad \text{VE}_k = \frac{\lambda_k}{\sum_{j=1}^{p} \lambda_j}
$$ (eq-cap15-pca)

donde:

- $z_j$: métrica $j$ estandarizada ($z_{ij} = (x_{ij} - \bar{x}_j)/s_j$).
- $w_{kj}$: *loading* (peso) de la métrica $j$ en el componente $k$.
- $\lambda_k$: eigenvalor (varianza capturada por el componente $k$).
- $\text{VE}_k$: porcentaje de información total que refleja el eje $k$.

:::{warning} Regla de reporte para mapas PCA
Todo mapa PCA debe mostrar en sus ejes el **porcentaje de varianza explicada** y un **nombre interpretativo** obtenido de los *loadings*. Si la suma $\text{VE}_1 + \text{VE}_2$ baja de ~60 %, advierte que el plano oculta una porción grande de la información y apóyate más en las tablas. Además, **agrupa y detecta anomalías sobre las 8 métricas completas**, nunca solo sobre las 2 coordenadas del mapa.
:::

## Un canal visual por cada mensaje

Si mezclas dos significados en el mismo canal (por ejemplo, color tanto para el grupo como para la alerta), el lector no logra separarlos. Usa una asignación limpia:

:::{table} Canales visuales recomendados para un mapa de grupos y anomalías
:label: tbl-canales-visuales

| Canal visual | Qué comunica | Aplicación en el tablero |
|---|---|---|
| **Posición $(X, Y)$** | Parecido aproximado | Coordenadas $(PC_1, PC_2)$ |
| **Color de relleno** | Grupo (K-means) | Crecimiento, Defensivo, Rezagado, Eventos de volumen |
| **Contorno** | Nivel de alerta | Rojo = Alta, Naranja = Media (siempre con texto en tabla) |
| **Etiqueta de texto** | Qué revisar primero | Solo tickers en alerta Alta o Media (no las 100 acciones) |
:::

## Tablas de métricas por grupo y por alerta

Un tablero profesional acompaña el mapa con cuatro tablas:

1. **Perfil por grupo:** número de activos, promedios de retorno, volatilidad, Sharpe, *max drawdown*, pico de volumen y conteo de alertas.
2. **Matriz sector × grupo:** comprueba si el modelo solo repite sectores o revela comportamientos nuevos.
3. **Bitácora de alertas:** lista de acción con ticker, nivel, grupo, *score* de Isolation Forest, motivo (métrica con mayor $|z|$) y valor de $z$.
4. **Resumen por nivel:** verifica si las acciones alertadas realmente tienen métricas más extremas que las normales.

### Reglas prácticas para leer el mapa y diseñar las tablas

Al presentar una proyección PCA 2D junto a sus tablas, conviene respetar cinco reglas de lectura y diseño:

- **Lee distancias con cautela:** dos puntos cercanos tienen fichas parecidas *en lo que alcanza a ver el plano*, pero pueden diferir en el porcentaje de varianza no mostrado.
- **No confundas lejanía con alerta:** un activo puede quedar en la orilla por una combinación lineal coherente (por ejemplo, alto retorno con alta volatilidad) sin ser aislado rápidamente por Isolation Forest, y viceversa.
- **Alineación y unidades consistentes:** en toda tabla, alinea números a la derecha, usa siempre las mismas unidades y decimales por columna y ordena las filas por la variable que guía la acción (`Score_anomalia` o `Sharpe`).
- **Color accesible:** nunca confíes el significado únicamente a rojo y verde; refuerza cada nivel con etiquetas de texto (`Alta`, `Media`, `Vigilancia`, `Normal`) y contornos diferenciados.
- **Etiquetado selectivo:** en un universo de 100 acciones, etiquetar todos los puntos vuelve ilegible la gráfica. Etiqueta solo las alertas prioritarias (`Alta` y `Media`) y deja el detalle completo en la tabla.

### Cómo interpretar las flechas de un *biplot*

Cuando agregas flechas de *loadings* sobre el mapa PCA (*biplot*), cada flecha indica hacia dónde «empuja» una métrica estandarizada:

- Flechas que apuntan en la **misma dirección** representan métricas positivamente correlacionadas (por ejemplo, volatilidad y beta).
- Flechas en **sentido opuesto** reflejan relación inversa.
- Flechas **más largas** indican métricas mejor representadas en el plano 2D.

## Ejemplo resuelto: lectura de un *z-score* y un motivo de alerta

En el laboratorio de 100 acciones, supón que la volatilidad anual promedio es `31.4 %` con desviación estándar de `8.2 %`, y una emisora (`TSLA` en el ejemplo ilustrativo de clase) registra `57.1 %`:

$$
z = \frac{57.1 - 31.4}{8.2} = \frac{25.7}{8.2} \approx \mathbf{+3.13}
$$

Un valor $z = +3.13$ significa que la acción está más de **tres desviaciones estándar por encima del promedio**. Si `Volatilidad` resulta ser la métrica con mayor $|z|$ entre las ocho de esa acción, aparece en la bitácora como el **motivo principal** de la alerta.

## Laboratorio en Python

Usamos el archivo **simulado** `datos/precios_100_tickers_simulados.csv` (`100` tickers en `10` sectores × `187` días hábiles, `2026-01-02` a `2026-09-30`), con eventos plantados de volumen y riesgo para ilustrar el funcionamiento del mapa y las tablas.

**1. Construir la ficha de 8 métricas, estandarizar y proyectar con PCA 2D.**

```python
import numpy as np, pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.ensemble import IsolationForest

df = pd.read_csv("../datos/precios_100_tickers_simulados.csv", parse_dates=["Fecha"])
precios = df.pivot(index="Fecha", columns="Ticker", values="Cierre")
volumen = df.pivot(index="Fecha", columns="Ticker", values="Volumen")
sector = df.drop_duplicates("Ticker").set_index("Ticker")["Sector"]

ret = np.log(precios / precios.shift(1)).dropna()
mercado = ret.mean(axis=1)

m = pd.DataFrame(index=precios.columns)
m["Retorno_anual"] = ret.mean() * 252
m["Volatilidad_anual"] = ret.std() * np.sqrt(252)
m["Sharpe"] = (m["Retorno_anual"] - 0.04) / m["Volatilidad_anual"]
riqueza = precios / precios.iloc[0]
m["Max_drawdown"] = (riqueza / riqueza.cummax() - 1).min()
m["Beta"] = ret.apply(lambda x: np.cov(x, mercado)[0, 1] / mercado.var())
m["Peor_dia"] = ret.min()
m["Log_volumen"] = np.log(volumen.mean())
m["Pico_volumen"] = volumen.max() / volumen.median()
m.insert(0, "Sector", sector)

metricas = m.columns.drop("Sector").tolist()
X = StandardScaler().fit_transform(m[metricas])
pca = PCA(n_components=2, random_state=42)
Z = pca.fit_transform(X)
m["PC1"], m["PC2"] = Z[:, 0], Z[:, 1]
ve = pca.explained_variance_ratio_
print(f"PC1 explica {ve[0]:.1%} | PC2 explica {ve[1]:.1%} | Total 2D: {ve.sum():.1%}")
print(pd.DataFrame(pca.components_.T, index=metricas, columns=["PC1", "PC2"]).round(3).sort_values("PC1", ascending=False).to_string())
```

```text
PC1 explica 35.8% | PC2 explica 30.9% | Total 2D: 66.7%
                     PC1    PC2
Max_drawdown       0.561  0.108
Sharpe             0.476  0.355
Retorno_anual      0.455  0.392
Peor_dia           0.323 -0.391
Log_volumen       -0.012  0.144
Pico_volumen      -0.031  0.110
Beta              -0.257  0.500
Volatilidad_anual -0.283  0.523
```

El plano 2D explica **66.7 %** de la varianza: `PC1` ordena **desempeño y menor caída** (derecha = mejor Sharpe, retorno y drawdown), mientras `PC2` ordena **riesgo y sensibilidad al mercado** (arriba = mayor volatilidad y beta).

**2. Agrupar con K-means (`K = 4`), detectar alertas con Isolation Forest y generar las tablas.**

```python
for k in range(3, 7):
    etq = KMeans(n_clusters=k, n_init=30, random_state=42).fit_predict(X)
    print(f"K={k}: silueta={silhouette_score(X, etq):.3f}")

km = KMeans(n_clusters=4, n_init=30, random_state=42).fit(X)
m["Grupo_id"] = km.labels_
perf = m.groupby("Grupo_id")[metricas].mean()
nombres = {}
g_ev = perf["Pico_volumen"].idxmax(); nombres[g_ev] = "Eventos de volumen"
resto = perf.drop(g_ev)
g_cr = resto["Sharpe"].idxmax(); nombres[g_cr] = "Crecimiento"
resto = resto.drop(g_cr)
g_df = resto["Volatilidad_anual"].idxmin(); nombres[g_df] = "Defensivo"
for g in resto.index.drop(g_df): nombres[g] = "Rezagado"
m["Grupo"] = m["Grupo_id"].map(nombres)

iso = IsolationForest(n_estimators=300, contamination=0.10, random_state=42).fit(X)
m["Score_anomalia"] = -iso.score_samples(X)
p96, p90, p80 = m["Score_anomalia"].quantile([0.96, 0.90, 0.80])
m["Alerta"] = np.select([m["Score_anomalia"] >= p96, m["Score_anomalia"] >= p90, m["Score_anomalia"] >= p80], ["Alta", "Media", "Vigilancia"], default="Normal")
Zdf = pd.DataFrame(X, index=m.index, columns=metricas)
m["Motivo"] = Zdf.abs().idxmax(axis=1)
m["z_motivo"] = [round(float(Zdf.loc[t, c]), 2) for t, c in zip(m.index, m["Motivo"])]

tabla_grupo = m.groupby("Grupo").agg(
    N=("Sector", "size"),
    Ret_pct=("Retorno_anual", lambda s: round(s.mean()*100, 1)),
    Vol_pct=("Volatilidad_anual", lambda s: round(s.mean()*100, 1)),
    Sharpe=("Sharpe", lambda s: round(s.mean(), 2)),
    MaxDD_pct=("Max_drawdown", lambda s: round(s.mean()*100, 1)),
    Pico_vol=("Pico_volumen", lambda s: round(s.mean(), 1)),
    Alertas_AM=("Alerta", lambda s: int(s.isin(["Alta", "Media"]).sum())),
).sort_values("Sharpe", ascending=False)
print("\nTabla por grupo:\n", tabla_grupo.to_string())
print("\nTop 6 alertas Alta/Media:\n", m[m.Alerta.isin(["Alta","Media"])].sort_values("Score_anomalia", ascending=False).head(6)[["Alerta","Grupo","Score_anomalia","Motivo","z_motivo"]].round(3).to_string())
```

```text
K=3: silueta=0.269
K=4: silueta=0.275
K=5: silueta=0.234
K=6: silueta=0.238

Tabla por grupo:
                     N  Ret_pct  Vol_pct  Sharpe  MaxDD_pct  Pico_vol  Alertas_AM
Grupo                                                                            
Crecimiento         29     41.1     30.2    1.21      -17.3       2.1           4
Eventos de volumen   2     30.5     29.5    0.79      -21.8      10.3           2
Defensivo           51     15.5     19.6    0.53      -14.9       2.2           2
Rezagado            18    -46.0     27.3   -1.86      -39.2       2.1           2

Top 6 alertas Alta/Media:
       Alerta               Grupo  Score_anomalia        Motivo  z_motivo
Ticker                                                                   
S7T9     Alta            Rezagado           0.715  Max_drawdown     -4.37
S1T9     Alta  Eventos de volumen           0.661  Pico_volumen      5.54
S8T9     Alta         Crecimiento           0.610      Peor_dia     -5.47
S9T9     Alta  Eventos de volumen           0.556  Pico_volumen      7.42
S7T4    Media            Rezagado           0.550  Max_drawdown     -2.71
S3T4    Media           Defensivo           0.523          Beta     -2.05
```

:::{figure} figuras/cap-15-mapa-pca-alertas.png
:label: fig-cap15-mapa
:alt: Mapa PCA 2D de 100 tickers simulados coloreados por grupo K-means y con contornos rojos y naranjas destacando las alertas Alta y Media de Isolation Forest.
:width: 95%

Mapa PCA 2D (`66.7 %` de varianza explicada) separando los cuatro grupos por color y las alertas Alta/Media por contorno y etiqueta. Datos simulados.
:::

## Actividad: «Ustedes son el comité»

*En equipos de tres (15 minutos).*

1. Nombra `PC1` y `PC2` con tus propias palabras usando los *loadings* del laboratorio.
2. El mapa muestra `66.7 %` de la información. ¿Qué podría quedar escondido en el `33.3 %` restante?
3. ¿Por qué una acción puede verse lejos en el mapa y *no* ser alerta (o al revés)?
4. Elige tres tickers de la tabla de alertas para revisar el lunes y justifica cada uno en una línea.

## Resumen

- Un mapa PCA 2D siempre reporta el porcentaje de varianza explicada y nombra sus ejes según los *loadings*.
- Agrupamos y detectamos anomalías sobre las variables completas, no sobre la proyección 2D.
- Asignar un canal visual por concepto (posición, color, contorno y etiqueta) evita saturar la gráfica.
- Toda visualización ejecutiva necesita sus tablas de respaldo: perfil por grupo y bitácora de alertas con motivo y $z$.

## Ejercicios

**15.1.** Un mapa PCA 2D explica `32 %` en PC1 y `21 %` en PC2. ¿Cumple la regla práctica del 60 %? ¿Qué advertencia pondrías en el pie de figura?

**15.2.** Si la media de `Pico_volumen` en un panel es `2.2×` con desviación de `1.1×`, calcula el $z$-score de una acción con pico de `8.8×`.

**15.3.** Menciona tres errores frecuentes al diseñar tablas de métricas para un comité de inversión y cómo corregirlos.

## Lecturas recomendadas

**Stephen Few.** *Why Most Dashboards Fail*. Principios prácticos de claridad visual para tableros ejecutivos.

**Documentación de scikit-learn.** *Principal Component Analysis (PCA)*. [scikit-learn.org/stable/modules/decomposition.html#pca](https://scikit-learn.org/stable/modules/decomposition.html#pca).

---

*Elaboración del Mtro. Arturo Emmanuel Sánchez Muñoz, Universidad de Guadalajara, a partir de sus clases, cuadernos y casos. La estructura, la redacción y el código se trabajaron con apoyo de inteligencia artificial.*
