---
title: "Cap. 1. Integración de fuentes, control temporal y leakage"
short_title: "1. Integración y leakage"
---

*Tema 1.1 del programa: integración de fuentes y control temporal (1.1.1); prevención de leakage (1.1.2).*

## La pregunta financiera

Una institución financiera quiere segmentar empresas con la información disponible al cierre de diciembre de 2024. Reúne ventas, deuda, precios de acciones e indicadores económicos. Al revisar la base, alguien nota que varios reportes financieros de 2024 se publicaron en enero y febrero de 2025. **¿Qué información estaba realmente disponible el día en que se tomó la decisión?**

El problema no está en el algoritmo, sino en los datos: el modelo está usando información del futuro.

:::{admonition} Al terminar este capítulo podrás
:class: tip
- Integrar fuentes con distinta frecuencia, unidad y calendario.
- Distinguir la fecha a la que se refiere un dato de la fecha en que se conoció.
- Reconocer y evitar las formas más comunes de leakage temporal.
:::

## Por qué empezar por los datos

Los **modelos no supervisados** buscan patrones en datos que no traen una respuesta correcta. En un modelo supervisado, comparar la predicción con el resultado real puede revelar un error. Aquí no existe esa comparación: si los datos tienen un problema, el problema puede aparecer como si fuera un patrón.

Un banco puede encontrar cuatro grupos de clientes muy bien separados y descubrir después que un grupo solo reunía a quienes tenían el ingreso capturado en miles de pesos. El algoritmo funcionó; los datos no.

La **curación de datos** es el proceso de reunir, revisar, limpiar, transformar y documentar los datos antes de modelar. Los capítulos 1 a 4 recorren sus pasos.

## Integrar fuentes

Integrar es combinar tablas de distinto origen en una sola. Antes de unirlas hay que revisar cuatro aspectos.

:::{table} Qué revisar antes de unir dos fuentes
:label: tbl-integrar

| Aspecto | Pregunta | Ejemplo del problema |
|---|---|---|
| Llave | ¿Qué identifica a cada registro en ambas tablas? | Una tabla usa la clave de pizarra y otra la razón social |
| Unidad | ¿Los montos están en la misma escala y moneda? | Una empresa reporta en miles y las demás en millones |
| Frecuencia | ¿Cada cuánto hay un dato? | Precios diarios y reportes trimestrales |
| Fecha | ¿Cuándo se conoció el dato? | Cifras de diciembre publicadas en febrero |
:::

Los tres primeros problemas suelen notarse. El cuarto es más peligroso, porque la tabla resultante se ve perfecta.

## Control temporal: las dos fechas de un dato

Todo dato financiero tiene al menos dos fechas:

- **Fecha de corte:** el periodo que describe. Un reporte anual puede tener corte al 31 de diciembre.
- **Fecha de publicación:** el día en que cualquiera pudo conocerlo.

Un conjunto de datos respeta el tiempo cuando, para cada fecha de decisión $t$, solo usa los datos que cumplen

$$
\text{fecha de publicación} \le t
$$ (eq-disponible)

A esto se le llama construir la base **en el punto del tiempo** (*point in time*): tal como la habría visto una persona ese día.

:::{warning} Las cifras corregidas también cuentan
Si una empresa corrige en junio su reporte de marzo, la cifra corregida no existía en abril. Muchas bases guardan solo la última versión. Si es tu caso, anótalo como una limitación.
:::

## Qué es el leakage

El **leakage** (fuga de información) ocurre cuando el análisis usa información que no estaría disponible en el momento de aplicarlo {cite:p}`kaufman2012`. En modelos no supervisados no infla una métrica de predicción, pero sí crea grupos que nadie habría podido formar a tiempo.

:::{table} Formas comunes de leakage temporal
:label: tbl-leakage

| Forma | Ejemplo | Cómo evitarla |
|---|---|---|
| Fecha equivocada | Unir reportes por fecha de corte | Unir por fecha de publicación |
| Relleno hacia atrás | Llenar un precio faltante con el del día siguiente | Usar el último valor conocido |
| Estadísticas de todo el periodo | Estandarizar 2025 con la media de 2025 y 2026 | Calcular media y desviación solo con el pasado |
| Selección posterior | Incluir solo empresas que siguen cotizando hoy | Usar la lista de empresas vigente en cada fecha |
| Variable posterior | Agrupar clientes con un dato de cobranza que ocurrió después | Revisar cuándo nace cada variable |
:::

La cuarta forma tiene nombre propio: **sesgo de supervivencia**. Las empresas que quebraron o dejaron la bolsa desaparecen de la muestra, y el riesgo parece menor de lo que fue.

:::{note} ¿Siempre es un error usar todo el periodo?
No. Si el propósito es describir lo que ya pasó, puedes usar toda la historia. Es leakage cuando presentas el resultado como si se hubiera podido usar en una fecha anterior. Por eso hay que declarar el propósito del análisis.
:::

## Ejemplo resuelto: ¿qué reporte se conocía?

Un comité decide el **28 de febrero de 2025**. Tiene estos reportes de tres empresas ficticias:

| Empresa | Corte | Publicación | Deuda / activos |
|---|---|---|---|
| A | 30-sep-2024 | 28-oct-2024 | 0.42 |
| A | 31-dic-2024 | 14-feb-2025 | 0.47 |
| B | 30-sep-2024 | 25-oct-2024 | 0.55 |
| B | 31-dic-2024 | 12-mar-2025 | 0.71 |
| C | 30-sep-2024 | 30-oct-2024 | 0.38 |
| C | 31-dic-2024 | 28-feb-2025 | 0.36 |

**Paso 1. Aplicar la regla.** Con [](#eq-disponible) descartamos los reportes publicados después del 28 de febrero. Solo sale el de B con corte a diciembre.

**Paso 2. Tomar el más reciente de los que quedan.**

| Empresa | Dato que se conocía | Dato si unimos por corte |
|---|---|---|
| A | 0.47 | 0.47 |
| B | **0.55** | **0.71** |
| C | 0.36 | 0.36 |

**Paso 3. Interpretar.** Al unir por fecha de corte, B aparece con un endeudamiento de 0.71 que nadie conocía. Quizá el algoritmo la mandaría a un grupo de alto riesgo, y el equipo creería que el modelo «se anticipó». No se anticipó: leyó un reporte que aún no existía.

El caso de C deja otra duda: se publicó el mismo día de la decisión. Si el comité sesionó a las 9:00 y el reporte salió a las 18:00, tampoco estaba disponible. Cuando no conoces la hora, lo prudente es usar los datos a partir del día siguiente.

## Laboratorio en Python

[Abrir el cuaderno en Google Colab](https://colab.research.google.com/github/arteschzm/modelos-no-supervisados-finanzas/blob/main/cuadernos/cap-01-curacion-integracion-leakage.ipynb). Usamos dos archivos simulados de ocho emisoras ficticias: precios diarios y reportes trimestrales.

**1. Cargar y mirar.**

```python
import pandas as pd

DATOS = "https://raw.githubusercontent.com/arteschzm/modelos-no-supervisados-finanzas/main/datos/"

precios = pd.read_csv(DATOS + "precios_emisoras.csv", parse_dates=["fecha"])
reportes = pd.read_csv(DATOS + "reportes_trimestrales.csv",
                       parse_dates=["fecha_corte", "fecha_publicacion"])

print("Precios: ", precios.shape, precios["fecha"].min().date(), "a", precios["fecha"].max().date())
print("Reportes:", reportes.shape)
print(reportes.groupby("unidad")["emisora"].unique())
```

```text
Precios:  (3113, 5) 2025-01-02 a 2026-06-30
Reportes: (48, 8)
unidad
miles de pesos                                              [BARRANCA]
millones de pesos    [ALTEÑA, CHAPALA, MINERVA, TAPATIO, NOVATEC, Z...
Name: emisora, dtype: object
```

Una emisora reporta en miles de pesos. Si no se corrige, sus ingresos parecerán mil veces mayores.

**2. Igualar unidades.**

```python
montos = ["ingresos", "utilidad", "deuda", "activos"]
en_miles = reportes["unidad"] == "miles de pesos"
reportes.loc[en_miles, montos] = reportes.loc[en_miles, montos] / 1000
reportes["unidad"] = "millones de pesos"
reportes["endeudamiento"] = reportes["deuda"] / reportes["activos"]
```

**3. Unir de las dos formas.** `merge_asof` busca, para cada fecha de decisión, el último registro anterior o igual. La única diferencia entre ambas uniones es la fecha que se usa.

```python
decision = pd.DataFrame({"emisora": sorted(precios["emisora"].unique())})
decision["fecha"] = pd.Timestamp("2026-02-27")

def ultimo_reporte(base, columna_fecha):
    derecha = reportes.sort_values(columna_fecha)
    return pd.merge_asof(base.sort_values("fecha"), derecha,
                         left_on="fecha", right_on=columna_fecha, by="emisora")

correcta = ultimo_reporte(decision, "fecha_publicacion").set_index("emisora")
con_fuga = ultimo_reporte(decision, "fecha_corte").set_index("emisora")

comparacion = pd.DataFrame({
    "corte conocido": correcta["fecha_corte"].dt.date,
    "corte con fuga": con_fuga["fecha_corte"].dt.date,
    "se publicó el": con_fuga["fecha_publicacion"].dt.date,
}).sort_index()
comparacion["hay fuga"] = comparacion["corte conocido"] != comparacion["corte con fuga"]
print(comparacion)
```

```text
          corte conocido corte con fuga se publicó el  hay fuga
emisora                                                        
ALTEÑA        2025-12-31     2025-12-31    2026-02-23     False
BARRANCA      2025-09-30     2025-12-31    2026-03-08      True
CHAPALA       2025-09-30     2025-12-31    2026-03-03      True
CIMATARIO     2025-09-30     2025-12-31    2026-03-04      True
MINERVA       2025-09-30     2025-12-31    2026-03-12      True
NOVATEC       2025-12-31     2025-12-31    2026-02-15     False
TAPATIO       2025-09-30     2025-12-31    2026-03-07      True
ZAPOPIA       2025-12-31     2025-12-31    2026-02-26     False
```

En cinco de las ocho emisoras, unir por fecha de corte introduce un reporte de diciembre que se publicó en marzo. La tabla no da ningún error y tampoco tiene huecos; por eso este problema pasa inadvertido.

**4. Poner una alarma.** Una validación corta impide que el error regrese cuando alguien modifique el código.

```python
def validar_sin_futuro(tabla):
    futuros = tabla[tabla["fecha_publicacion"] > tabla["fecha"]]
    if len(futuros) > 0:
        return f"ALERTA: {len(futuros)} registros usan información futura"
    return "Correcto: todos los datos ya eran públicos"

print("Unión por publicación:", validar_sin_futuro(correcta.reset_index()))
print("Unión por corte:      ", validar_sin_futuro(con_fuga.reset_index()))
```

```text
Unión por publicación: Correcto: todos los datos ya eran públicos
Unión por corte:       ALERTA: 5 registros usan información futura
```

## Actividad: el modelo que sabía demasiado

Una institución agrupa clientes con información de 2024. Por error, el analista incluyó un reporte de 2025.

**Para discutir en equipo:**

1. ¿Qué significa que el modelo haya usado información de 2025?
2. ¿Qué tendrían que preguntar para saber qué estaba disponible en 2024?
3. ¿El problema está en el algoritmo o en los datos?
4. ¿Qué podría pasar si el banco diseña un producto con esos grupos?

## Resumen

- En modelos no supervisados no hay una respuesta correcta que delate los errores: los problemas de datos se disfrazan de patrones.
- Antes de unir fuentes, revisa llave, unidad, frecuencia y fecha.
- Cada dato tiene fecha de corte y fecha de publicación. Para decidir, manda la de publicación.
- El leakage también entra al rellenar faltantes, estandarizar o elegir la muestra.
- Una validación automática vale más que la buena memoria.

## Ejercicios

**1.1.** Un indicador económico de marzo se publica el 22 de abril y se corrige el 20 de mayo. ¿Qué valor puedes usar en una decisión del 30 de abril? ¿Y del 31 de mayo?

**1.2.** En el laboratorio, cambia la fecha de decisión al 30 de abril de 2026. ¿Cuántas emisoras presentan fuga?

**1.3.** Clasifica cada caso como leakage o uso válido y justifica: (a) describir los grupos de emisoras de 2025 con todos los datos de 2025; (b) rellenar el precio del lunes con el del martes para una señal que se calcula el lunes; (c) estudiar el riesgo de 2020 a 2025 solo con empresas que cotizan hoy.

## Lecturas recomendadas

**Kaufman, S., Rosset, S., Perlich, C., y Stitelman, O. (2012).** Leakage in data mining: Formulation, detection, and avoidance. *ACM Transactions on Knowledge Discovery from Data, 6*(4). Definición formal y ejemplos.

**James, G., Witten, D., Hastie, T., y Tibshirani, R. (2021).** *An introduction to statistical learning* (2.ª ed.). Springer. Capítulo 12, aprendizaje no supervisado.
