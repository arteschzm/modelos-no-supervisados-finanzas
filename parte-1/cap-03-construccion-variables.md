---
title: "Cap. 3. Construcción de variables"
short_title: "3. Construcción de variables"
---

*Tema 1.3 del programa: ventanas temporales y rolling stats (1.3.1); indicadores financieros básicos (1.3.2).*

## La pregunta financiera

Un analista tiene 389 precios diarios de cada una de ocho emisoras. Un algoritmo de agrupamiento no puede comparar directamente una acción de 48 pesos con otra de 120, ni sabe qué significa «riesgosa». **¿Cómo se resume la historia de un activo en pocas variables comparables?**

Una variable bien construida puede describir el fenómeno mejor que el dato original. El precio dice cuánto cuesta una acción; la volatilidad dice qué tan incierto es tenerla.

:::{admonition} Al terminar este capítulo podrás
:class: tip
- Calcular rendimientos y estadísticas en ventanas móviles.
- Construir indicadores financieros que permitan comparar empresas de distinto tamaño.
- Reunir todo en una tabla de perfiles lista para agrupar.
:::

## De precios a rendimientos

Los precios no son comparables entre emisoras y suelen tener tendencia. Por eso trabajamos con **rendimientos**:

$$
r_t = \ln\!\left(\frac{P_t}{P_{t-1}}\right)
$$ (eq-rend)

$P_t$ es el precio de cierre del día $t$, $P_{t-1}$ el del día anterior y $\ln$ el logaritmo natural. Para cambios pequeños, el rendimiento logarítmico es casi igual al cambio porcentual. Su ventaja es que se puede sumar: el rendimiento de un mes es la suma de los rendimientos diarios.

## Ventanas temporales

Una **ventana** toma varias observaciones consecutivas para calcular una medida. Una **ventana móvil** (*rolling window*) avanza un día a la vez y repite el cálculo.

:::{table} Tres estadísticas móviles
:label: tbl-moviles

| Medida | Qué calcula en cada ventana | Qué cuenta |
|---|---|---|
| Media móvil | El promedio | La dirección reciente |
| Volatilidad móvil | La desviación estándar de los rendimientos | La incertidumbre reciente |
| Volumen relativo | El volumen de hoy entre su media reciente | Si hoy hubo más actividad de lo normal |
:::

La volatilidad diaria se convierte en anual al multiplicarla por $\sqrt{252}$, porque hay cerca de 252 días de operación en un año. Esta regla supone que los rendimientos diarios no están correlacionados entre sí.

### Cuánto debe medir la ventana

- **Corta (10 a 20 días):** reacciona rápido, pero es ruidosa.
- **Larga (60 a 250 días):** es estable, pero tarda en mostrar un cambio.

No hay una longitud correcta para todo. Elige la que corresponda al horizonte de la decisión y prueba si la conclusión cambia con otra.

:::{warning} Las ventanas centradas miran al futuro
Una ventana centrada usa días posteriores a la fecha que describe. En pandas, `rolling(20)` mira hacia atrás; `rolling(20, center=True)` no. Para decisiones usa siempre la primera.
:::

## Indicadores financieros

Un indicador divide una cifra entre otra para quitar el efecto del tamaño.

:::{table} Indicadores básicos para construir perfiles
:label: tbl-indicadores

| Indicador | Fórmula | Pregunta que responde |
|---|---|---|
| Crecimiento | $\dfrac{\text{Ingresos}_t-\text{Ingresos}_{t-1}}{\text{Ingresos}_{t-1}}$ | ¿Vende más que antes? |
| Margen neto | $\dfrac{\text{Utilidad}}{\text{Ingresos}}$ | ¿Cuánto gana por cada peso vendido? |
| Endeudamiento | $\dfrac{\text{Deuda}}{\text{Activos}}$ | ¿Qué parte de sus recursos es prestada? |
| Beta | $\dfrac{\text{Cov}(r_i,r_m)}{\text{Var}(r_m)}$ | ¿Cuánto se mueve cuando se mueve el mercado? |
| Máxima caída | $\min_t\left(\dfrac{P_t}{\max_{s\le t}P_s}-1\right)$ | ¿Cuánto llegó a perder desde su punto más alto? |
:::

En la beta, $r_i$ es el rendimiento de la emisora y $r_m$ el del mercado. Un valor de 1.2 indica que, en promedio, la emisora se mueve 1.2 % cuando el mercado se mueve 1 %.

### Cuántas variables usar

Más variables no siempre es mejor. Si incluyes volatilidad a 20, 60 y 250 días, el riesgo cuenta tres veces en la distancia y domina los grupos. Conviene elegir una variable por cada dimensión que le importe a la decisión: rendimiento, riesgo, liquidez y solidez financiera.

## Ejemplo resuelto

Una acción cierra cinco días en 100, 102, 99, 103 y 104 pesos.

**Paso 1. Rendimientos.** Con [](#eq-rend), el del segundo día es $\ln(102/100)=0.0198$, es decir, 1.98 %.

| Día | Precio | Rendimiento (%) | Media móvil de 3 días | Volatilidad móvil de 3 rendimientos (%) |
|---|---|---|---|---|
| 1 | 100 | — | — | — |
| 2 | 102 | 1.98 | — | — |
| 3 | 99 | −2.99 | 100.33 | — |
| 4 | 103 | 3.96 | 101.33 | 3.58 |
| 5 | 104 | 0.97 | 102.00 | 3.48 |

**Paso 2. Volatilidad del día 4.** Los tres rendimientos son 1.98, −2.99 y 3.96. Su media es 0.99 y su desviación estándar, 3.58 %.

**Paso 3. Anualizar.** $3.58\%\times\sqrt{252}=56.8\%$. Con solo tres datos este número es muy inestable; sirve para practicar el cálculo, no para decidir.

**Paso 4. Máxima caída.** El precio más alto antes de caer fue 102 y el mínimo posterior, 99: $99/102-1=-2.9\%$.

Observa los espacios vacíos al inicio. Una ventana de 20 rendimientos deja sin valor los primeros 19. No los rellenes: en esas fechas todavía no había historia suficiente.

## Laboratorio en Python

[Abrir el cuaderno en Google Colab](https://colab.research.google.com/github/arteschzm/modelos-no-supervisados-finanzas/blob/main/cuadernos/cap-03-construccion-variables.ipynb). Partimos de los precios con la limpieza del capítulo 2.

**1. Precios limpios y rendimientos.**

```python
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

DATOS = "https://raw.githubusercontent.com/arteschzm/modelos-no-supervisados-finanzas/main/datos/"
datos = pd.read_csv(DATOS + "precios_emisoras.csv", parse_dates=["fecha"])
datos = datos.drop_duplicates(["fecha", "emisora"])

precio = datos.pivot(index="fecha", columns="emisora", values="cierre")
volumen = datos.pivot(index="fecha", columns="emisora", values="volumen")
centavos = precio / precio.shift(1).rolling(20, min_periods=5).median() > 80
precio = precio.where(~centavos, precio / 100).ffill(limit=2)

rend = np.log(precio / precio.shift(1)).dropna()
mercado = rend.mean(axis=1)          # índice simple: promedio de las ocho emisoras
print(rend.shape)
```

```text
(388, 8)
```

**2. Volatilidad móvil.**

```python
vol20 = rend.rolling(20).std() * np.sqrt(252) * 100
vol60 = rend.rolling(60).std() * np.sqrt(252) * 100

fig, eje = plt.subplots(figsize=(9, 4))
eje.plot(vol20["MINERVA"], label="20 días", linewidth=1)
eje.plot(vol60["MINERVA"], label="60 días", linewidth=2)
eje.set_ylabel("Volatilidad anual (%)")
eje.legend()
plt.show()
```

:::{figure} figuras/cap-03-volatilidad-movil.png
:label: fig-cap-03-volatilidad-movil
:alt: Volatilidad anualizada de una emisora con ventanas de 20 y 60 días. La de 20 días sube y baja mucho más que la de 60.
:width: 100%

Volatilidad móvil de MINERVA. La ventana corta reacciona antes y también exagera los cambios.
:::

**3. Perfil de mercado de cada emisora.**

```python
perfil = pd.DataFrame({
    "rendimiento": rend.mean() * 252 * 100,
    "volatilidad": rend.std() * np.sqrt(252) * 100,
    "beta": rend.apply(lambda r: r.cov(mercado) / mercado.var()),
    "max_caida": (precio / precio.cummax() - 1).min() * 100,
    "importe_M": (precio * volumen).mean() / 1e6,
})
print(perfil.round(2))
```

```text
           rendimiento  volatilidad  beta  max_caida  importe_M
emisora                                                        
ALTEÑA           -2.34        14.91  0.51     -18.14      42.86
BARRANCA         -3.60        17.07  0.51     -17.35      19.23
CHAPALA           6.57        12.43  0.38     -10.11      30.89
CIMATARIO        29.55        29.62  1.11     -36.40      49.30
MINERVA          28.03        24.59  1.08     -16.50     245.53
NOVATEC           3.92        37.01  1.72     -38.46     168.33
TAPATIO          15.35        22.59  0.96     -12.88     130.73
ZAPOPIA          53.74        38.80  1.74     -29.93     113.32
```

`importe_M` es el importe diario promedio operado en millones de pesos: precio por volumen. Es nuestra medida de liquidez.

**4. Agregar solidez financiera.** Usamos el último reporte publicado antes del cierre del periodo, como en el capítulo 1.

```python
rep = pd.read_csv(DATOS + "reportes_trimestrales.csv",
                  parse_dates=["fecha_corte", "fecha_publicacion"])
rep = rep[rep["fecha_publicacion"] <= precio.index.max()].sort_values("fecha_publicacion")
ultimo = rep.groupby("emisora").last()

perfil["margen"] = ultimo["utilidad"] / ultimo["ingresos"] * 100
perfil["endeudamiento"] = ultimo["deuda"] / ultimo["activos"] * 100
print(perfil[["margen", "endeudamiento"]].round(1))
```

```text
           margen  endeudamiento
emisora                         
ALTEÑA       13.1           51.4
BARRANCA     13.5           29.0
CHAPALA      18.5           30.4
CIMATARIO     7.6           40.9
MINERVA       6.9           61.4
NOVATEC      10.1           48.8
TAPATIO      19.0           43.0
ZAPOPIA      15.1           27.1
```

BARRANCA reporta en miles de pesos y aquí no fue necesario convertir: al dividir dos cifras de la misma empresa, la unidad se cancela. Es otra ventaja de los indicadores.

**5. Revisar variables repetidas.**

```python
print(perfil.corr().round(2)[["volatilidad"]])
```

```text
               volatilidad
rendimiento           0.66
volatilidad           1.00
beta                  0.99
max_caida            -0.83
importe_M             0.50
margen               -0.37
endeudamiento         0.01
```

La correlación entre volatilidad y beta es de 0.99: en este conjunto cuentan casi la misma historia. Si dejas ambas, el riesgo pesa doble al agrupar. Conviene conservar una y anotar por qué. Con solo ocho emisoras, toma estas correlaciones como una señal, no como una prueba.

## Actividad: perfiles de licenciaturas

*Caso ficticio con fines didácticos.* Una universidad quiere comparar cinco licenciaturas entre 2020 y 2024. Tiene aspirantes, admitidos, inscritos, promedio de ingreso e ingreso familiar.

**En equipo:**

1. Construyan la tasa de admisión y la tasa de inscripción. ¿Qué cifra va en cada denominador?
2. Propongan una variable de crecimiento y una media móvil. ¿Qué ventana usarían con solo cinco años?
3. ¿Qué dos variables medirían casi lo mismo? ¿Con cuál se quedarían?

## Resumen

- Los rendimientos permiten comparar activos con precios distintos.
- Una ventana móvil describe el comportamiento reciente; su longitud es una decisión.
- Los indicadores quitan el efecto del tamaño y de la unidad.
- Las variables repetidas pesan de más en la distancia.
- El resultado es una tabla con un renglón por activo y una columna por característica.

## Ejercicios

**3.1.** Una empresa vendió 850 millones y tuvo una utilidad de 68 millones. El año anterior vendió 800. Calcula su margen neto y su crecimiento.

**3.2.** Una acción cierra en 50, 55, 52, 60, 48 y 54 pesos. Calcula su máxima caída e indica entre qué días ocurrió.

**3.3.** En el laboratorio, calcula la volatilidad solo con 2026. ¿Cambia el orden de las emisoras de menor a mayor riesgo?

## Lecturas recomendadas

**Markowitz, H. (1952).** Portfolio selection. *The Journal of Finance, 7*(1), 77–91. Origen de describir un activo por su rendimiento y su riesgo.

**James, G., Witten, D., Hastie, T., y Tibshirani, R. (2021).** *An introduction to statistical learning* (2.ª ed.). Springer. Capítulo 12, sobre la elección de variables al agrupar.
