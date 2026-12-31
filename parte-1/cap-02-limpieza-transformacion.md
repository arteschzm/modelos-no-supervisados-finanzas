---
title: "Cap. 2. Limpieza y transformación de datos"
short_title: "2. Limpieza y transformación"
---

*Tema 1.2 del programa: faltantes y atípicos (1.2.1); normalización y escalamiento (1.2.2).*

## La pregunta financiera

Recibes esta tabla de siete clientes:

| Cliente | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| Edad | 20 | 21 | 19 | 22 | 20 | **120** | 21 |
| Ingreso mensual ($) | 12,000 | 14,000 | — | 13,500 | 11,800 | 13,000 | **950,000** |

Hay un faltante y dos valores extremos. Es casi seguro que 120 años sea un error. Un ingreso de 950,000 pesos podría ser un error o el cliente más importante del banco. **¿Un dato extremo es un error o es justo lo que el riesgo quiere ver?**

:::{admonition} Al terminar este capítulo podrás
:class: tip
- Elegir un tratamiento para los faltantes y justificarlo.
- Detectar atípicos con un método que no dependa de ellos mismos.
- Escalar variables y explicar cómo cambia la distancia entre observaciones.
:::

## Limpiar y transformar no es lo mismo

**Limpiar** es detectar y tratar faltantes, errores, duplicados y atípicos. **Transformar** es cambiar la forma de representar los datos para analizarlos mejor. Primero se limpia y después se transforma: si estandarizas con la edad de 120 años adentro, el error queda repartido en toda la columna.

## Datos faltantes

Un faltante es un valor que no quedó registrado. Antes de rellenarlo, pregunta **por qué falta**.

:::{table} Tres situaciones de datos faltantes
:label: tbl-faltantes

| Situación | Ejemplo | Riesgo de borrar los renglones |
|---|---|---|
| Falta por azar | El sistema falló un día | Bajo: solo pierdes datos |
| Depende de otra variable conocida | Los clientes de una sucursal no tienen ingreso capturado | Medio: esa sucursal desaparece |
| Depende del propio valor | Quien gana mucho prefiere no declararlo | Alto: los ingresos altos quedan fuera |
:::

Las opciones más comunes son:

- **Eliminar** el renglón, si son pocos casos y faltan por azar.
- **Imputar**, es decir, poner un valor estimado: media, mediana, moda o un valor calculado con otras variables.
- **Conservar la señal:** agregar una columna que indique que el dato faltaba.
- **Arrastrar el último valor conocido**, en series de precios.

:::{warning} Interpolar puede traer información del futuro
Interpolar entre lunes y miércoles para estimar el martes usa el precio del miércoles. Es válido para describir el pasado, pero es leakage si la variable alimenta una decisión del martes. En ese caso usa `ffill()`, que solo repite el último dato conocido.
:::

## Datos atípicos

Un **atípico** (*outlier*) es una observación muy alejada de las demás. No todo atípico es un error.

:::{table} Qué hacer con un atípico
:label: tbl-atipicos

| Origen | Ejemplo | Tratamiento |
|---|---|---|
| Error de captura | Edad de 120, precio en centavos | Corregir con la fuente o marcar como faltante |
| Evento real | Una acción sube 38 % por una oferta de compra | Conservar, documentar y decidir si debe influir en los grupos |
| Otra población | Una empresa entre personas físicas | Analizar por separado |
:::

### Dos reglas para detectarlos

La regla del **valor z** mide a cuántas desviaciones estándar está un dato de la media:

$$
z_i = \frac{x_i-\bar{x}}{s}
$$ (eq-z)

Aquí $x_i$ es el dato, $\bar{x}$ es la media y $s$ es la desviación estándar. Suele marcarse como atípico si $|z_i|>3$. Su debilidad es que el propio atípico infla la media y la desviación.

La regla del **rango intercuartílico** usa los cuartiles, que casi no se mueven por un extremo. Marca como atípico lo que quede fuera de

$$
\left[\,Q_1-1.5\,(Q_3-Q_1),\;\; Q_3+1.5\,(Q_3-Q_1)\,\right]
$$ (eq-iqr)

donde $Q_1$ y $Q_3$ son los valores que dejan debajo al 25 % y al 75 % de los datos.

## Escalamiento

Muchos métodos de este libro miden distancias. Si una variable está en pesos y otra en años, los pesos deciden todo.

:::{table} Tres formas de escalar
:label: tbl-escalas

| Método | Fórmula | Resultado | Cuidado |
|---|---|---|---|
| Estandarización | $\dfrac{x-\bar{x}}{s}$ | Media 0 y desviación 1 | Sensible a atípicos |
| Mínimo-máximo | $\dfrac{x-x_{\min}}{x_{\max}-x_{\min}}$ | Entre 0 y 1 | Un solo extremo aplasta a los demás |
| Robusto | $\dfrac{x-\text{mediana}}{Q_3-Q_1}$ | Centro en 0 | Los atípicos siguen lejos, pero no afectan la escala |
:::

Escalar no elimina información ni corrige errores. Decide cuánto pesa cada variable en la distancia; por eso también es una decisión de análisis. Si aplicas la misma escala a todas, declaras que todas importan igual.

## Ejemplo resuelto

### Detectar la edad de 120

Con las siete edades, la media es 34.7 y la desviación estándar, 37.6. El valor z de 120 es

$$
z = \frac{120-34.7}{37.6} = 2.27
$$

La regla de 3 desviaciones **no lo detecta**. En una muestra de siete datos ningún valor z puede pasar de $(n-1)/\sqrt{n}=2.27$: el extremo se esconde detrás de la desviación que él mismo provocó.

Con el rango intercuartílico, $Q_1=20$ y $Q_3=21.5$. El límite superior es $21.5+1.5(1.5)=23.75$, y 120 queda marcado sin duda.

### Imputar el ingreso faltante

Con los seis ingresos conocidos, la media es 169,050 y la mediana, 13,250. Imputar con la media le daría al cliente 3 un ingreso que no se parece al de nadie. La mediana es una mejor opción aquí.

### Escalar cambia al vecino más cercano

En una cartera, la edad tiene una desviación estándar de 12 años y el ingreso, de 8,000 pesos. Comparamos tres clientes:

| Cliente | Edad | Ingreso |
|---|---|---|
| A | 25 | 20,000 |
| B | 60 | 20,500 |
| C | 26 | 24,000 |

| Distancia | Sin escalar | Escalada |
|---|---|---|
| A a B | $\sqrt{35^2+500^2}=501$ | $\sqrt{(35/12)^2+(500/8000)^2}=2.92$ |
| A a C | $\sqrt{1^2+4000^2}=4{,}000$ | $\sqrt{(1/12)^2+(4000/8000)^2}=0.51$ |

Sin escalar, el cliente más parecido a A es B, aunque le lleva 35 años. Al escalar, es C.

## Laboratorio en Python

[Abrir el cuaderno en Google Colab](https://colab.research.google.com/github/arteschzm/modelos-no-supervisados-finanzas/blob/main/cuadernos/cap-02-limpieza-transformacion.ipynb). El archivo de precios trae cuatro tipos de problemas puestos a propósito.

**1. Diagnosticar antes de corregir.**

```python
import numpy as np
import pandas as pd

DATOS = "https://raw.githubusercontent.com/arteschzm/modelos-no-supervisados-finanzas/main/datos/"
precios = pd.read_csv(DATOS + "precios_emisoras.csv", parse_dates=["fecha"])

print("Renglones:             ", len(precios))
print("Duplicados:            ", precios.duplicated(["fecha", "emisora"]).sum())
print("Cierres faltantes:     ", precios["cierre"].isna().sum())
print("Días con volumen cero: ", (precios["volumen"] == 0).sum())
```

```text
Renglones:              3113
Duplicados:             1
Cierres faltantes:      5
Días con volumen cero:  1
```

**2. Buscar saltos imposibles.** Comparamos cada precio con la mediana de los 20 días anteriores. `shift(1)` evita que el precio se compare consigo mismo.

```python
precios = precios.drop_duplicates(["fecha", "emisora"]).sort_values(["emisora", "fecha"])
referencia = precios.groupby("emisora")["cierre"].transform(
    lambda s: s.shift(1).rolling(20, min_periods=5).median())
precios["razon"] = precios["cierre"] / referencia

sospechosos = precios[(precios["razon"] > 3) | (precios["razon"] < 1 / 3)]
print(sospechosos[["fecha", "emisora", "cierre", "razon"]].to_string(index=False, float_format="%.2f"))
```

```text
     fecha emisora  cierre  razon
2025-09-09 TAPATIO 6666.00  97.17
```

Una razón cercana a 100 apunta a un precio capturado en centavos. Es un error de unidad, no un evento de mercado, y se puede corregir.

**3. Limpiar con reglas escritas.**

```python
def limpiar(df):
    """Corrige centavos y arrastra hasta 2 días el último precio conocido."""
    df = df.copy()
    centavos = df["razon"].between(80, 120)
    df.loc[centavos, "cierre"] = df.loc[centavos, "cierre"] / 100
    df["imputado"] = df["cierre"].isna()
    df["cierre"] = df.groupby("emisora")["cierre"].ffill(limit=2)
    return df.drop(columns="razon")

limpios = limpiar(precios)
print("Faltantes después de limpiar:", limpios["cierre"].isna().sum())
print("Precios imputados:           ", limpios["imputado"].sum())
```

```text
Faltantes después de limpiar: 0
Precios imputados:            5
```

La columna `imputado` conserva la señal: más adelante sabremos qué valores son estimados.

**4. Medir el efecto.** Un solo error puede cambiar por completo el perfil de una emisora.

```python
def volatilidad(df, emisora):
    s = df[df["emisora"] == emisora].set_index("fecha")["cierre"]
    r = np.log(s / s.shift(1))
    return r.std() * np.sqrt(252) * 100

print(f"Volatilidad anual de TAPATIO con el error: {volatilidad(precios, 'TAPATIO'):6.1f} %")
print(f"Volatilidad anual de TAPATIO corregida:    {volatilidad(limpios, 'TAPATIO'):6.1f} %")
```

```text
Volatilidad anual de TAPATIO con el error:  526.2 %
Volatilidad anual de TAPATIO corregida:      22.6 %
```

**5. Escalar.**

```python
from sklearn.preprocessing import MinMaxScaler, RobustScaler, StandardScaler

ingreso = np.array([[12000], [14000], [13500], [11800], [13000], [950000]])
tabla = pd.DataFrame({"ingreso": ingreso.ravel()})
for nombre, escala in [("estándar", StandardScaler()), ("min-max", MinMaxScaler()),
                       ("robusta", RobustScaler())]:
    tabla[nombre] = escala.fit_transform(ingreso).ravel().round(3)
print(tabla.to_string(index=False))
```

```text
 ingreso  estándar  min-max  robusta
   12000    -0.450    0.000   -0.769
   14000    -0.444    0.002    0.462
   13500    -0.445    0.002    0.154
   11800    -0.450    0.000   -0.892
   13000    -0.447    0.001   -0.154
  950000     2.236    1.000  576.462
```

Con las dos primeras escalas, los cinco ingresos comunes quedan casi pegados. Con la robusta se distinguen entre sí, y el extremo sigue siendo visible.

:::{note} Una diferencia pequeña de cálculo
`StandardScaler` divide entre la desviación calculada con $n$, y pandas usa $n-1$. Con muchas observaciones casi no se nota.
:::

## Actividad: el banco que encontró clientes perfectos

Un banco agrupa a 10,000 clientes y obtiene cuatro grupos muy claros. Después descubre que algunos ingresos están en pesos y otros en miles, que hay clientes duplicados y que al 15 % le falta información.

**Para discutir en equipo:**

1. ¿Qué grupo pudo haber creado el problema de unidades?
2. ¿Qué harían con el 15 % de faltantes y qué preguntarían antes?
3. ¿Cómo afectan los duplicados al centro de un grupo?
4. Escriban tres reglas de limpieza que otra persona pueda repetir.

## Resumen

- Primero se limpia y después se transforma.
- La razón por la que falta un dato importa más que la técnica para rellenarlo.
- Un atípico se investiga antes de borrarse.
- El valor z falla en muestras pequeñas; el rango intercuartílico resiste mejor.
- Escalar decide cuánto pesa cada variable en la distancia.

## Ejercicios

**2.1.** Calcula los límites del rango intercuartílico para los seis ingresos conocidos. Usa $Q_1=12{,}250$ y $Q_3=13{,}875$. ¿El ingreso de 950,000 es atípico? ¿Lo eliminarías?

**2.2.** Escala con mínimo-máximo las edades 20, 21, 19, 22, 20 y 21, sin el 120. Repite con el 120 y compara el valor que recibe la edad de 22.

**2.3.** En el laboratorio, cambia `ffill(limit=2)` por `ffill(limit=1)`. ¿Cuántos faltantes quedan y por qué?

## Lecturas recomendadas

**James, G., Witten, D., Hastie, T., y Tibshirani, R. (2021).** *An introduction to statistical learning* (2.ª ed.). Springer. Capítulo 12, sobre el efecto de escalar las variables.

**Hastie, T., Tibshirani, R., y Friedman, J. (2009).** *The elements of statistical learning* (2.ª ed.). Springer. Sección 9.6, datos faltantes.
