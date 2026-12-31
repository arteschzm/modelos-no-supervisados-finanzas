---
title: "Cap. 4. Documentación y riesgos: la data card"
short_title: "4. Data card, supuestos y sesgos"
---

*Tema 1.4 del programa: data card del conjunto (1.4.1); supuestos y sesgos potenciales (1.4.2).*

## La pregunta financiera

Un banco usa K-means para segmentar a 100,000 clientes con su edad, ingresos, saldo, transacciones y uso de la app. Uno de los cuatro grupos recibe el nombre de «clientes de alto valor» y se decide ofrecerles productos exclusivos.

Después alguien revisa el origen de los datos: cubren solo tres meses, falta el ingreso del 15 % de los clientes, se excluyó a los inactivos y nadie anotó las transformaciones. **¿Podemos confiar en que ese grupo representa a los mejores clientes?**

:::{admonition} Al terminar este capítulo podrás
:class: tip
- Elaborar la data card de un conjunto de datos financieros.
- Distinguir un supuesto, un sesgo y un riesgo.
- Medir cuánto cambia un resultado por una decisión de limpieza.
:::

## Por qué documentar

Documentar es hacer **trazable** el dato: que cualquiera pueda saber de dónde salió, qué se le hizo y para qué sirve. Un modelo puede encontrar patrones correctamente en datos que no representan a quien creemos.

La documentación responde cinco preguntas:

1. **Origen:** ¿de dónde vienen los datos?
2. **Cobertura:** ¿a quién representan?
3. **Transformación:** ¿qué se modificó?
4. **Calidad:** ¿qué problemas tienen?
5. **Limitaciones:** ¿qué no podemos concluir?

## La data card

Una **data card** es la ficha técnica de un conjunto de datos. La idea se inspira en propuestas para que cada conjunto se publique con una descripción de su origen, composición y usos recomendados {cite:p}`gebru2021`.

:::{table} Componentes de una data card
:label: tbl-datacard

| Componente | Pregunta que responde |
|---|---|
| Identificación | ¿Cómo se llama, qué versión es y quién responde por ella? |
| Propósito | ¿Para qué se creó? |
| Origen y periodo | ¿De qué fuente viene y qué fechas cubre? |
| Cobertura | ¿A quién representa y a quién deja fuera? |
| Variables | ¿Qué significa cada columna y en qué unidad está? |
| Procesamiento | ¿Qué se limpió, imputó, eliminó o transformó? |
| Calidad | ¿Cuántos faltantes, duplicados y atípicos hay? |
| Limitaciones y riesgos | ¿Qué no se debe concluir y qué podría salir mal? |
:::

Una buena data card es corta y específica. «Los datos fueron limpiados» no dice nada. «Se arrastró el último precio conocido en 5 observaciones, con un máximo de 2 días seguidos» se puede revisar.

## Supuesto, sesgo y riesgo

:::{table} Tres conceptos que suelen confundirse
:label: tbl-supuestos

| Concepto | Qué es | Pregunta |
|---|---|---|
| Supuesto | Algo que damos por válido para poder analizar | ¿Qué estamos dando por cierto? |
| Sesgo | Una distorsión sistemática de los datos o del análisis | ¿Qué puede estar torcido y hacia dónde? |
| Riesgo | La consecuencia de decidir con esa distorsión | ¿Qué puede ocurrir y a quién afecta? |
:::

Los tres se encadenan. En el banco: suponemos que la base representa a toda la cartera; al excluir a los inactivos, la actividad promedio parece mayor de lo que es; con ese dato, el banco podría diseñar una estrategia que no sirve para una parte de sus clientes.

Un supuesto debe ser **explícito, justificado y evaluable**. Si no hay forma de comprobarlo, dilo.

### Dónde nacen los sesgos

- **En los datos:** personas o periodos poco representados, faltantes que no son al azar.
- **En el procesamiento:** registros eliminados, valores imputados, variables elegidas.
- **En el modelo:** algoritmo, número de grupos y forma de medir la distancia.

Cada etapa del proceso puede introducir daños distintos {cite:p}`suresh2021`. Por eso no basta con revisar los datos al principio.

## Ejemplo resuelto: la data card del banco

| Componente | Contenido |
|---|---|
| Identificación | Segmentación de clientes bancarios. Versión y responsable: **no documentados** |
| Propósito | Identificar patrones de comportamiento financiero |
| Periodo | Enero a marzo de 2026 |
| Cobertura | 100,000 clientes. Excluye a quienes no tuvieron movimientos en 90 días o más |
| Variables | Edad, ingresos, saldo, transacciones, uso de la app |
| Procesamiento | Estandarización. Tratamiento de faltantes: **no documentado** |
| Calidad | 15 % de faltantes en ingresos |
| Limitaciones | Un solo trimestre; los clientes inactivos no están representados |

**Paso 1. Supuesto.** El ingreso, el saldo y las transacciones de un trimestre describen el valor de un cliente.

**Paso 2. Sesgo.** Enero a marzo puede incluir gastos y pagos de temporada. Además, si quienes no declaran su ingreso son distintos de los demás, el 15 % faltante distorsiona al grupo de «alto valor».

**Paso 3. Riesgo.** El banco ofrece beneficios a clientes que solo tuvieron un buen trimestre y deja fuera a otros valiosos.

**Paso 4. Recomendación.** Usar los grupos para explorar, no para asignar productos. Antes de decidir: ampliar el periodo, estudiar los faltantes y comparar con los clientes inactivos.

## Laboratorio en Python

[Abrir el cuaderno en Google Colab](https://colab.research.google.com/github/arteschzm/modelos-no-supervisados-finanzas/blob/main/cuadernos/cap-04-documentacion-riesgos.ipynb). Primero generamos parte de la ficha con código y luego medimos un sesgo.

**1. Una ficha que se escribe sola.**

```python
import numpy as np
import pandas as pd

DATOS = "https://raw.githubusercontent.com/arteschzm/modelos-no-supervisados-finanzas/main/datos/"
precios = pd.read_csv(DATOS + "precios_emisoras.csv", parse_dates=["fecha"])

def ficha(df, nombre, fecha, llave):
    return pd.Series({
        "Nombre": nombre,
        "Periodo": f"{df[fecha].min().date()} a {df[fecha].max().date()}",
        "Registros": len(df),
        "Duplicados por llave": int(df.duplicated(llave).sum()),
        "Faltantes": int(df.isna().sum().sum()),
        "Columnas": ", ".join(df.columns),
    })

print(ficha(precios, "precios_emisoras", "fecha", ["fecha", "emisora"]).to_string())
```

```text
Nombre                                         precios_emisoras
Periodo                                 2025-01-02 a 2026-06-30
Registros                                                  3113
Duplicados por llave                                          1
Faltantes                                                     5
Columnas                fecha, emisora, sector, cierre, volumen
```

**2. El diccionario de variables.**

```python
diccionario = pd.DataFrame({
    "tipo": precios.dtypes.astype(str),
    "faltantes": precios.isna().sum(),
    "distintos": precios.nunique(),
})
diccionario["descripción"] = [
    "Día de operación", "Clave de la emisora (ficticia)", "Sector económico",
    "Precio de cierre en pesos", "Acciones operadas en el día"]
print(diccionario.to_string())
```

```text
                   tipo  faltantes  distintos                     descripción
fecha    datetime64[us]          0        389                Día de operación
emisora             str          0          8  Clave de la emisora (ficticia)
sector              str          0          5                Sector económico
cierre          float64          5       2516       Precio de cierre en pesos
volumen           int64          0       3111     Acciones operadas en el día
```

El código cuenta; la persona interpreta. El propósito, las limitaciones y los riesgos no se pueden generar automáticamente.

**3. Medir el sesgo de excluir a los inactivos.** Simulamos 10,000 clientes, donde quienes tienen menos saldo dejan de operar con más frecuencia.

```python
rng = np.random.default_rng(42)
n = 10_000
clientes = pd.DataFrame({"saldo": rng.lognormal(mean=9.5, sigma=0.9, size=n)})
prob_inactivo = 0.45 - 0.35 * clientes["saldo"].rank(pct=True)
clientes["activo"] = rng.random(n) > prob_inactivo

todos = clientes["saldo"].median()
solo_activos = clientes.loc[clientes["activo"], "saldo"].median()
print(f"Clientes excluidos:         {1 - clientes['activo'].mean():.1%}")
print(f"Saldo mediano, todos:       ${todos:,.0f}")
print(f"Saldo mediano, solo activos: ${solo_activos:,.0f}")
print(f"Diferencia:                 {solo_activos / todos - 1:+.1%}")
```

```text
Clientes excluidos:         27.5%
Saldo mediano, todos:       $13,202
Saldo mediano, solo activos: $15,071
Diferencia:                 +14.2%
```

Quitar a los inactivos eliminó a más de una cuarta parte de la cartera y elevó el saldo mediano 14 %. Nadie alteró un solo dato: la regla de exclusión bastó para que la cartera pareciera más rica. Ese porcentaje pertenece a la simulación; en un caso real hay que medirlo.

## Actividad: auditores del conjunto de datos

En equipos de tres, revisen el caso del banco durante 15 minutos e identifiquen:

- 2 supuestos
- 3 sesgos potenciales
- 2 riesgos
- 3 datos que faltan en la data card

Cierren con una recomendación de tres renglones: ¿usarían la segmentación?, ¿bajo qué condiciones?

## Resumen

- La data card permite evaluar los datos antes de evaluar el modelo.
- Un buen registro es específico: cuántos datos, qué regla y por qué.
- Un supuesto se da por válido, un sesgo distorsiona y un riesgo tiene consecuencias.
- Excluir registros también es una decisión de análisis y su efecto se puede medir.
- Un modelo bien ejecutado puede llevar a una conclusión equivocada si los datos no representan a quien creemos.

## Ejercicios

**4.1.** Clasifica cada frase como supuesto, sesgo o riesgo: (a) «el volumen refleja la liquidez de la emisora»; (b) «la muestra solo incluye empresas que siguen cotizando»; (c) «el fondo podría no vender a tiempo».

**4.2.** Reescribe esta nota para que se pueda revisar: «Se quitaron algunos datos raros y se normalizó».

**4.3.** En el laboratorio, cambia `0.35` por `0` en `prob_inactivo`. ¿Qué pasa con la diferencia y qué dice eso sobre los datos que faltan al azar?

## Lecturas recomendadas

**Gebru, T., et al. (2021).** Datasheets for datasets. *Communications of the ACM, 64*(12), 86–92. Preguntas para documentar un conjunto de datos.

**Suresh, H., y Guttag, J. (2021).** A framework for understanding sources of harm throughout the machine learning life cycle. *EAAMO '21*. Dónde puede originarse un sesgo.

**Mitchell, M., et al. (2019).** Model cards for model reporting. *Proceedings of FAT\* '19*, 220–229. La misma idea aplicada a modelos.
