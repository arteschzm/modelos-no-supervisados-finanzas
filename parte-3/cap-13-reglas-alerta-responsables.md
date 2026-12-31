---
title: "Cap. 13. Reglas de alerta y responsables"
short_title: "13. Reglas de alerta y responsables"
---

*Tema 3.3 del programa: indicadores operativos (3.3.1); protocolo de comunicación (3.3.2).*

## La pregunta financiera

El modelo de detección de anomalías de FinPago MX ya produce puntajes excelentes en el laboratorio. Sin embargo, al pasar a operación nadie sabe si una alerta significa «bloquear tarjeta de inmediato», «enviar a revisión» o «solo guardar en bitácora», y las alertas terminan en un correo colectivo que nadie abre a tiempo. **¿Quién actúa cuando salta la alerta, en cuánto tiempo y cómo sabemos si el sistema funciona?**

En gestión de riesgo operacional, **una alerta sin dueño es solo ruido**. El modelo entrega una señal; el protocolo convierte esa señal en decisiones oportunas, medibles y auditables.

:::{admonition} Al terminar este capítulo podrás
:class: tip
- Definir indicadores operativos de calidad, rapidez y carga para un sistema de alertas.
- Diseñar niveles de severidad (rojo, amarillo, verde) con acción concreta, responsable, suplente y SLA.
- Construir un protocolo de comunicación y una matriz RACI para evitar fatiga de alertas y vacíos de responsabilidad.
:::

## De la señal a la regla de alerta

Toda regla operativa completa articula cinco elementos:

1. **Señal:** puntaje o condición medible (p. ej., `score >= 0.677`).
2. **Severidad:** pocos niveles bien diferenciados (Rojo, Amarillo, Verde).
3. **Acción:** qué se hace exactamente con la operación o posición.
4. **Dueño:** una persona o rol concreto (nunca «el área de riesgo» en abstracto), más un suplente.
5. **Tiempo (SLA):** plazo máximo medible antes de escalar al siguiente nivel.

:::{warning} Cuatro errores frecuentes en operación
- **Fatiga de alertas:** demasiadas alertas de baja calidad hasta que el equipo las ignora.
- **Severidad sin consecuencia:** marcar todo como «crítico» borra la prioridad.
- **Dueño colectivo:** si todos son responsables, nadie responde.
- **Umbral congelado:** no recalibrar cuando cambian los costos o el comportamiento de los clientes.
:::

## Indicadores operativos (tres frentes)

Siguiendo la lógica operativa de gestión de alertas (*calidad, rapidez y carga*), medimos siete indicadores clave:

$$
\text{Precisión} = \frac{\text{VP}}{\text{VP} + \text{FP}}, \qquad \text{Sensibilidad} = \frac{\text{VP}}{\text{VP} + \text{FN}}, \qquad \text{Tasa FP} = \frac{\text{FP}}{\text{FP} + \text{VN}}
$$ (eq-kpis-calidad)

$$
\text{SLA} = \frac{\text{Alertas atendidas a tiempo}}{\text{Total de alertas}}, \qquad \text{Carga} = \frac{\text{Alertas diarias}}{\text{Número de analistas}}
$$ (eq-kpis-operacion)

donde:

- $\text{VP}$: fraudes o anomalías reales detectados (verdaderos positivos).
- $\text{FP}$: alertas falsas sobre operaciones normales (falsos positivos).
- $\text{FN}$: fraudes reales no detectados (falsos negativos).
- $\text{VN}$: operaciones normales correctamente sin alerta (verdaderos negativos).

:::{table} Los tres frentes de seguimiento operativo
:label: tbl-kpis-alerta

| Frente | Indicador | Qué pregunta responde |
|---|---|---|
| **Calidad** | Precisión, sensibilidad, tasa de FP | ¿Cuánto trabajo fue útil? ¿Cuánto se escapó? ¿A cuántos clientes molestamos? |
| **Rapidez** | Tiempo de detección y cumplimiento de SLA | ¿Qué tan rápido vemos el evento y respondemos dentro de plazo? |
| **Carga** | Alertas por analista y rezago diario | ¿Le alcanza la capacidad al equipo o se acumulan casos abiertos? |
:::

## Protocolo de comunicación y matriz RACI

El ciclo de vida de una alerta recorre seis pasos: **Detectar → Notificar → Triaje → Escalar → Actuar → Cerrar** (etiquetando el resultado para recalibrar el modelo después).

:::{table} Niveles de alerta y escalamiento (FinPago MX)
:label: tbl-niveles-alerta

| Nivel | Canal | Responsable directo | SLA / escalamiento |
|---|---|---|---|
| **Rojo** | Llamada y mensaje inmediato | Analista de guardia | 15 min; escala a Jefatura si no responde |
| **Amarillo** | Cola del sistema de casos | Mesa de monitoreo | 4 h; escala si sigue abierta al vencimiento |
| **Verde** | Reporte semanal | Jefatura de riesgo | Revisa si sube la tasa de fraude en verde |
:::

Para evitar traslapes o vacíos, la **matriz RACI** asigna un único responsable que rinde cuentas (**A**, *Accountable*) por actividad:

| Actividad | Analista | Mesa de monitoreo | Jefatura de riesgo | Ciencia de datos |
|---|---:|---:|---:|---:|
| Atender alerta roja | **R** | I | **A** | — |
| Revisar cola amarilla | C | **R** | **A** | — |
| Bloquear una tarjeta | **R** | I | **A** | — |
| Recalibrar umbral | C | C | **A** | **R** |
| Reporte semanal de KPIs | I | C | **A** | **R** |

*(R = ejecuta, A = rinde cuentas, C = se le consulta, I = se le informa.)*

### Cómo evitar el rezago y calibrar por capacidad

Supón que un equipo tiene $N_a$ analistas y cada uno puede revisar con rigor hasta $c_a$ casos por jornada. La **capacidad diaria total** es $C_{\text{día}} = N_a \cdot c_a$. Si el modelo dispara $A_{\text{día}}$ alertas en promedio:

- Cuando $A_{\text{día}} \le C_{\text{día}}$, la cola se mantiene bajo control y el SLA es alcanzable.
- Cuando $A_{\text{día}} > C_{\text{día}}$, se acumula un **rezago** de $A_{\text{día}} - C_{\text{día}}$ casos por día. En una sola semana hábil ese exceso se multiplica por cinco y los casos urgentes empiezan a vencerse sin revisión.

Cuando ocurre ese desbalance, existen tres palancas ordenadas antes de contratar más personal:

1. **Separar niveles:** subir a `Rojo` solo el percentil más crítico (bloqueo o llamada inmediata) y mantener en `Amarillo` la cola asíncrona.
2. **Enriquecer variables:** agregar reglas de contexto (como compras repetidas en pocos minutos o cambios de dispositivo) para elevar la precisión sin perder fraude grave.
3. **Ajustar el umbral con evidencia:** mover el corte hacia arriba documentando en la bitácora cuántos fraudes adicionales podrían escaparse y cuál es el costo aceptado por la jefatura.

### Señales para recalibrar el sistema

Un protocolo vivo fija de antemano **cuándo revisar los umbrales**:

- **Cambio en la tasa de alertas:** sube o baja más de 30 % durante dos semanas seguidas sin cambio en el volumen de operaciones.
- **Deterioro de calidad:** la precisión en nivel `Rojo` o `Amarillo` cae sostenidamente por debajo de la meta acordada.
- **Incumplimiento de SLA:** el cumplimiento diario cae bajo el umbral operativo (por ejemplo, `90 %`) durante varios días consecutivos.
- **Cambio de negocio o costos:** apertura de un canal nuevo (como comercio electrónico), aumento del ticket promedio o cambio en el costo de revisión manual.

## Ejemplo resuelto: 30 días de operación en pequeño

Supón una jornada de **200 transacciones** en una *fintech* con 2 fraudes reales. El sistema emite **10 alertas**, acierta **1 fraude**, deja pasar **1 fraude** y atiende **9 de las 10 alertas** dentro de su SLA con un equipo de **2 analistas**:

- $\text{VP} = 1$, $\text{FP} = 9$, $\text{FN} = 1$, $\text{VN} = 189$.
- **Precisión ([](#eq-kpis-calidad)):** $1 / (1 + 9) = \mathbf{10.0\%}$.
- **Sensibilidad:** $1 / (1 + 1) = \mathbf{50.0\%}$.
- **Tasa de FP:** $9 / (9 + 189) = 9/198 = \mathbf{4.55\%}$.
- **Cumplimiento de SLA ([](#eq-kpis-operacion)):** $9 / 10 = \mathbf{90.0\%}$.
- **Carga diaria:** $10 / 2 = \mathbf{5}$ alertas por analista.

Observa por qué conviene mirar **tendencias semanales** en lugar de un solo día: con apenas 1 o 2 fraudes diarios, un solo caso cambia la sensibilidad de 50 % a 100 %.

## Laboratorio en Python

Simulamos una **bitácora de 30 días** de alertas de `FinPago MX` (con semilla `42`) a partir de los puntajes de prueba obtenidos en el capítulo 12, clasificando cada caso en **Rojo**, **Amarillo** y **Verde**, y calculando sus KPIs operativos.

```python
import numpy as np, pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import IsolationForest

df = pd.read_csv("../datos/finpago_mx_simulado.csv")
df["log_monto"] = np.log1p(df["monto"])
df["log_dist"] = np.log1p(df["distancia_km"])
df["log_dias"] = np.log1p(df["dias_cuenta"])
feats = ["log_monto", "hora", "log_dist", "tx_24h", "log_dias"]

X_tr, X_te, y_tr, y_te = train_test_split(df[feats], df["es_fraude"], test_size=0.30, random_state=42, stratify=df["es_fraude"])
sc = StandardScaler().fit(X_tr)
iso = IsolationForest(n_estimators=200, contamination=0.02, random_state=42).fit(sc.transform(X_tr))
op = df.loc[X_te.index, ["tx_id", "monto", "es_fraude"]].copy()
op["score"] = -iso.score_samples(sc.transform(X_te))

# Umbrales operativos (top 0.5% Rojo, siguiente hasta umbral base Amarillo)
u_rojo = op["score"].quantile(0.995)
u_amar = 0.540
op["nivel"] = np.select([op["score"] >= u_rojo, op["score"] >= u_amar], ["Rojo", "Amarillo"], default="Verde")

resumen_nivel = op.groupby("nivel").agg(
    casos=("tx_id", "count"),
    fraudes=("es_fraude", "sum"),
    tasa_fraude_pct=("es_fraude", lambda s: round(s.mean() * 100, 2)),
).reindex(["Rojo", "Amarillo", "Verde"])
print(f"Umbrales -> Rojo >= {u_rojo:.3f} | Amarillo >= {u_amar:.3f}")
print(resumen_nivel.to_string())

# Simular 30 días de operación con 4 analistas
rng = np.random.default_rng(42)
op["dia"] = np.arange(len(op)) % 30 + 1
alertas = op[op["nivel"].isin(["Rojo", "Amarillo"])].copy()
alertas["a_tiempo"] = rng.random(len(alertas)) < np.where(alertas["nivel"] == "Rojo", 0.96, 0.91)
n_analistas = 4
print(f"\nAlertas totales (30 días): {len(alertas)} ({len(alertas)/30:.1f}/día | {len(alertas)/30/n_analistas:.2f}/analista/día)")
print(f"Cumplimiento global de SLA: {alertas['a_tiempo'].mean():.1%}")
```

*(Los valores exactos reproducibles se muestran y grafican en el cuaderno ejecutable del [capítulo 14](cap-14-aplicacion-financiera-3.ipynb).)*

## Actividad: ficha completa de regla de alerta

*Trabajo en equipos con el caso del canal de comercio electrónico de FinPago MX.*

Completa la ficha de siete elementos para el **nivel Rojo** y el **nivel Amarillo**:

| Elemento | Pregunta guía | Respuesta del equipo |
|---|---|---|
| Condición | ¿Qué puntaje o señal la dispara? | — |
| Severidad | ¿Rojo, amarillo o verde, y por qué? | — |
| Acción | ¿Qué se hace exactamente con la operación? | — |
| Responsable | ¿Quién la atiende y quién la respalda? | — |
| Tiempo (SLA) | ¿En cuánto debe atenderse? | — |
| Escalamiento | ¿A quién se avisa si no se cumple el plazo? | — |
| Cierre e indicador | ¿Cómo se registra y qué KPI la mide? | — |

## Resumen

- Una alerta sin dueño, acción y plazo máximo solo genera fatiga operativa.
- Los KPIs de un sistema de alertas cubren tres frentes: **calidad** (precisión, sensibilidad, tasa de FP), **rapidez** (detección y SLA) y **carga** (alertas por analista y rezago).
- El protocolo de seis pasos (**detectar → notificar → triaje → escalar → actuar → cerrar**) y la matriz **RACI** evitan vacíos de responsabilidad.
- Al haber pocos eventos reales diarios, los indicadores de calidad deben leerse en tendencias semanales o mensuales.

## Ejercicios

**13.1.** Escribe la fórmula de precisión y sensibilidad en términos de `VP`, `FP` y `FN`.

**13.2.** Un sistema emite 80 alertas diarias para un equipo de 4 analistas, cada uno con capacidad de 15 revisiones al día. ¿Cuál es el rezago diario si no se ajusta el umbral?

**13.3.** En una matriz RACI, ¿por qué cada fila debe tener **una sola letra A** (*Accountable*)?

**13.4.** Propón un criterio concreto para saber cuándo llegó el momento de **recalibrar** el umbral amarillo.

## Lecturas recomendadas

**Google SRE Workbook.** *Alerting on SLOs*. [sre.google/workbook/alerting-on-slos](https://sre.google/workbook/alerting-on-slos/). Buenas prácticas para evitar fatiga de alertas y definir indicadores de respuesta.

**Documentación de scikit-learn.** *Novelty and Outlier Detection*. [scikit-learn.org/stable/modules/outlier_detection.html](https://scikit-learn.org/stable/modules/outlier_detection.html).

---

*Elaboración del Mtro. Arturo Emmanuel Sánchez Muñoz, Universidad de Guadalajara, a partir de sus clases, cuadernos y casos. La estructura, la redacción y el código se trabajaron con apoyo de inteligencia artificial.*
