---
title: "Cap. 16. Estructura del tablero"
short_title: "16. Estructura del tablero"
---

*Tema 4.2 del programa: secciones mínimas y consistencia (4.2.1); buenas prácticas de claridad y trazabilidad (4.2.2).*

:::{warning} Borrador para revisión del autor
No se incluyeron láminas de clase específicas para este capítulo. Este borrador se redactó a partir del **programa oficial (V5799)** y de la estructura de tablero implementada en el cuaderno de laboratorio (`visualizacion-grupos-anomalias.ipynb`). Requiere revisión y ajustes del autor antes de publicarse como versión definitiva.
:::

## La pregunta financiera

Un analista puede tener un modelo sólido, gráficas bonitas y diez pestañas llenas de indicadores, y aun así dejar al comité de inversión sin saber qué decidir. **¿Qué debe incluir un tablero para que un comité entienda el hallazgo en un minuto y pueda auditarlo después?**

Un buen tablero (*dashboard*) no es un depósito de gráficas: es una **interfaz de decisión** que organiza la información de lo general a lo particular y mantiene consistencia y trazabilidad de principio a fin.

:::{admonition} Al terminar este capítulo podrás
:class: tip
- Estructurar un tablero financiero con sus cuatro secciones mínimas en orden lógico.
- Garantizar consistencia visual y numérica entre tarjetas KPI, gráficas y tablas.
- Aplicar prácticas de claridad y trazabilidad (fechas de corte, fuente, versión y si los datos son reales o simulados).
:::

## Secciones mínimas y consistencia

Siguiendo la arquitectura usada en el laboratorio del curso (Paso 9 del cuaderno de la Unidad 4), un tablero ejecutivo eficaz se organiza en **cuatro zonas** leídas de arriba hacia abajo:

:::{table} Las cuatro secciones mínimas de un tablero de grupos y anomalías
:label: tbl-secciones-tablero

| Orden | Sección | Qué contiene | Ejemplo en la Unidad 4 |
|---:|---|---|---|
| **1** | **Encabezado y KPIs** | Título, periodo, fuente y 3–4 indicadores resumen | `100` tickers, `66.7 %` varianza 2D, `10` alertas A+M, grupo con mejor Sharpe |
| **2** | **Gráfica principal** | Vista general de la estructura descubierta | Mapa PCA 2D con grupos por color y alertas por contorno |
| **3** | **Comparativos** | Desglose que valida y explica la vista principal | Barras de Sharpe por grupo y alertas apiladas por grupo |
| **4** | **Tabla de acción** | Lista ordenada de casos que exigen revisión | Bitácora con ticker, nivel, *score*, motivo y $z$ |
:::

### Reglas de consistencia

Un tablero pierde credibilidad si dos secciones se contradicen. Antes de publicarlo, verifica:

- **Mismos universos y fechas:** si el KPI dice «100 tickers (ene–sep 2026)», ninguna gráfica puede mostrar 98 acciones ni otra ventana temporal sin explicarlo.
- **Misma paleta y etiquetas:** si el grupo `Defensivo` es verde en el mapa PCA, debe ser verde en el comparativo de barras.
- **Mismas unidades y redondeo:** porcentajes con un decimal coherente (`15.5 %`), razones con dos decimales (`1.21`), alineación numérica a la derecha.
- **Cálculo único:** todos los KPIs, gráficas y tablas deben salir del mismo *DataFrame* o archivo maestro, nunca de copias editadas a mano.

### Plano visual de referencia (de lo general a lo accionable)

Un acomodo limpio que cabe en una sola pantalla o lámina ejecutiva sigue esta cuadrícula:

| Franja | Ancho aproximado | Propósito |
|---|---|---|
| **Fila 1 · KPIs** | 4 tarjetas iguales | Responde «¿qué tamaño tiene el análisis y qué salta a la vista?» en 5 segundos |
| **Fila 2 · Izquierda** | 50 % | Gráfica principal (mapa PCA 2D con grupos y contorno de alertas) |
| **Fila 2 · Derecha** | 50 % | Dos comparativos compactos (Sharpe por grupo y alertas apiladas por grupo) |
| **Fila 3 · Acción** | 100 % | Bitácora ordenada de alertas `Alta` y `Media` con motivo y valor $z$ |
| **Pie de página** | 100 % | Trazabilidad: fuente, fecha de corte, estatus real/simulado, modelo y responsable |

### Errores de diseño que impiden decidir

Incluso en equipos cuantitativos experimentados se repiten cinco errores frecuentes al armar tableros financieros:

1. **Saturación de indicadores:** mostrar 15 tarjetas KPI con el mismo peso visual hace que ninguna destaque.
2. **Gráficas de adorno:** medidores tipo velocímetro, pasteles con más de 5 rebanadas o barras en 3D dificultan comparar magnitudes.
3. **Ejes truncados sin aviso:** recortar el eje vertical de una gráfica de barras exagera diferencias pequeñas y confunde al comité.
4. **Falta de contexto de comparación:** decir «10 alertas» no significa nada sin aclarar «de 100 emisoras analizadas en 9 meses».
5. **Ausencia de acción:** terminar el tablero en el diagnóstico sin señalar qué revisar primero, quién responde ni en qué plazo.

## Buenas prácticas de claridad y trazabilidad

### Claridad visual

- **Un mensaje por gráfica:** evita ejes dobles innecesarios, sombras, gráficos 3D y exceso de leyendas.
- **Color con propósito y accesibilidad:** resalta solo lo que requiere atención (alertas Alta/Media) y acompaña siempre el color con texto (`Alta`, `Media`, `Vigilancia`) para personas con daltonismo.
- **Jerarquía de texto:** títulos que comunican el hallazgo o la pregunta, no solo la técnica («Sharpe por grupo» es más claro que «Gráfica 2»).
- **Espacio en blanco:** dejar aire entre bloques facilita el escaneo rápido en una reunión.

### Trazabilidad auditable

Todo tablero financiero destinado a comité debe incluir un **pie de trazabilidad** compacto con cinco datos:

1. **Fecha de corte** de los datos y fecha de generación del tablero.
2. **Fuente exacta** (y advertencia explícita si los datos son **simulados**).
3. **Versión del modelo y parámetros clave** (p. ej., `K=4`, `random_state=42`, `IsolationForest n=300`).
4. **Criterios de limpieza relevantes** (activos excluidos o imputados).
5. **Responsable** de la actualización y canal de revisión.

### Lista de control cuantitativa

Para evaluar de forma sencilla la consistencia de un tablero, puedes calcular el **índice de cobertura de trazabilidad**:

$$
T_{\text{tab}} = \frac{c_{\text{cumplidos}}}{c_{\text{totales}}}
$$ (eq-trazabilidad)

donde $c_{\text{cumplidos}}$ es el número de elementos obligatorios presentes (fecha de corte, fuente, estatus real/simulado, parámetros del modelo y responsable) y $c_{\text{totales}} = 5$. Un tablero listo para comité exige $T_{\text{tab}} = 1.00$ (`5/5`).

## Ejemplo resuelto: auditoría rápida de un tablero

Un equipo entrega un tablero de 100 acciones con estos datos: título «Resultados de clustering», KPI «10 alertas», gráfica con 96 puntos sin porcentaje de varianza en los ejes, pie de página vacío.

- **Trazabilidad ([](#eq-trazabilidad)):** solo cumple 0 de 5 elementos ($T_{\text{tab}} = \mathbf{0.00}$).
- **Consistencia:** el KPI reporta 100 tickers implícitos, pero la gráfica muestra 96 (4 fueron excluidos sin nota).
- **Corrección mínima:** nombrar los ejes con `%` de varianza, conciliar el conteo exacto (`n=96` en todo el tablero o explicar los 4 excluidos) y agregar el pie de trazabilidad completo.

## Laboratorio en Python

Verificamos en código una **función de auditoría de consistencia** antes de generar la vista ejecutiva del tablero (que se despliega completa en el [capítulo 18](cap-18-aplicacion-financiera-4.ipynb)).

```python
import pandas as pd

def verificar_consistencia_tablero(df_maestro, kpi_n, kpi_alertas, metadatos):
    checks = {
        "n_coincide": len(df_maestro) == kpi_n,
        "alertas_coincide": int(df_maestro["Alerta"].isin(["Alta", "Media"]).sum()) == kpi_alertas,
        "fecha_corte": bool(metadatos.get("fecha_corte")),
        "fuente": bool(metadatos.get("fuente")),
        "estatus_datos": metadatos.get("estatus") in ("real", "simulado"),
        "parametros": bool(metadatos.get("parametros")),
        "responsable": bool(metadatos.get("responsable")),
    }
    score_traz = sum(checks[k] for k in ["fecha_corte", "fuente", "estatus_datos", "parametros", "responsable"]) / 5
    return checks, score_traz

# Ejemplo ilustrativo de metadatos completos
meta_ok = {
    "fecha_corte": "2026-09-30",
    "fuente": "datos/precios_100_tickers_simulados.csv",
    "estatus": "simulado",
    "parametros": "K=4, IsolationForest(n=300, random_state=42)",
    "responsable": "Equipo de Análisis Cuantitativo",
}
print("Metadatos listos para auditoría:", meta_ok["estatus"], "|", meta_ok["fecha_corte"])
```

```text
Metadatos listos para auditoría: simulado | 2026-09-30
```

## Actividad en equipo: crítica de tablero

Intercambien el borrador del tablero del proyecto final (o el tablero de una sola imagen del capítulo 18) entre dos equipos. En 10 minutos revisen:

1. ¿Se entiende el mensaje principal en **30 segundos** sin explicación oral?
2. ¿Coinciden exactamente los conteos entre KPIs, gráficas y tabla de alertas?
3. ¿Qué elemento visual sobra y qué dato de trazabilidad falta?
4. Calcula $T_{\text{tab}}$ ([](#eq-trazabilidad)) para el tablero del otro equipo.

## Resumen

- Un tablero financiero eficaz organiza cuatro zonas: **KPIs arriba → gráfica principal → comparativos → tabla de acción**.
- La consistencia exige usar el mismo universo, ventana temporal, paleta y redondeo en todas las secciones.
- La claridad visual evita el ruido decorativo y acompaña siempre el color con etiquetas de texto.
- La trazabilidad ($T_{\text{tab}}$) registra fecha de corte, fuente, estatus real/simulado, parámetros y responsable.

## Ejercicios

**16.1.** Un tablero muestra el `PCA` en azul para `Crecimiento` y rojo para `Rezagado`, pero en la tabla de alertas usa rojo para `Alta` y azul para `Media`. ¿Por qué viola el principio de consistencia y cómo lo resolverías?

**16.2.** Redacta un pie de trazabilidad completo de dos renglones para el tablero de 100 tickers simulados del capítulo 15.

**16.3.** Explica en tres renglones por qué todos los KPIs, gráficas y tablas deben alimentarse del mismo archivo maestro y no de hojas copiadas manualmente.

## Lecturas recomendadas

**Stephen Few.** *Why Most Dashboards Fail*. [PDF](https://blogs.ischool.berkeley.edu/i247s13/files/2013/02/WhyMostDashboardsFail.pdf). Errores frecuentes de diseño de tableros ejecutivos.

**Mitchell, M. et al. (2019).** Model Cards for Model Reporting. *Proceedings of FAT* '19*, 220–229. Referencia sobre cómo documentar parámetros, alcance y límites junto a los resultados de un modelo.

**Gebru, T. et al. (2021).** Datasheets for datasets. *Communications of the ACM, 64*(12), 86–92. Guía para sostener la trazabilidad de las fuentes mostradas en el tablero.

---

*Borrador elaborado con apoyo de inteligencia artificial a partir del programa oficial (V5799) y del cuaderno de clase `visualizacion-grupos-anomalias.ipynb`. Pendiente de revisión final del Mtro. Arturo Emmanuel Sánchez Muñoz.*
