---
title: "Cap. 17. Nota ejecutiva y narrativa"
short_title: "17. Nota ejecutiva y narrativa"
---

*Tema 4.3 del programa: mensajes clave y límites del análisis (4.3.1); recomendaciones para la decisión (4.3.2).*

:::{warning} Borrador para revisión del autor
No se incluyeron láminas de clase específicas para este capítulo. Este borrador se redactó a partir del **programa oficial (V5799)** y del enfoque de comunicación para comités presente en los casos del libro. Requiere revisión y ajustes del autor antes de publicarse como versión definitiva.
:::

## La pregunta financiera

Después de semanas de limpieza, agrupamiento, PCA y detección de anomalías, el director general solo leerá **una página**. No le interesa qué función de `scikit-learn` usaste: necesita saber qué encontraste, qué tan confiable es y qué decisión recomiendas tomar el lunes. **¿Cómo se transforma un análisis técnico en una nota ejecutiva de una página clara, honesta y accionable?**

Un modelo sin narrativa se archiva; una narrativa sin evidencia ni límites engaña. La nota ejecutiva une ambos mundos en un formato breve y directo.

:::{admonition} Al terminar este capítulo podrás
:class: tip
- Redactar una nota ejecutiva de una página estructurada en mensajes clave, evidencia, límites y recomendaciones.
- Comunicar con precisión la incertidumbre y los límites de un modelo no supervisado.
- Formular recomendaciones concretas con acción, responsable, plazo e indicador de seguimiento.
:::

## Mensajes clave y límites del análisis

Una nota ejecutiva sigue la **pirámide invertida**: la conclusión va primero, no al final. Quien solo lee el primer párrafo debe llevarse la recomendación y los tres datos principales que la respaldan.

### Estructura recomendada (1 página)

1. **Encabezado (2 líneas):** título con verbo de decisión, fecha de corte, audiencia (comité) y responsable.
2. **Resumen ejecutivo (3–4 líneas):** qué problema se analizó, qué se encontró y cuál es la recomendación principal.
3. **Tres mensajes clave con evidencia:** cada afirmación cuantificada con la cifra exacta de la tabla o el tablero.
4. **Límites del análisis (obligatorio):** qué **no** puede afirmar el modelo (ver lista abajo).
5. **Recomendaciones para la decisión:** tabla compacta de acciones concretas, responsable, plazo y criterio de éxito.

### Cuatro límites que siempre deben declararse

En modelos no supervisados para finanzas, omitir los límites es tan grave como un error de código:

- **Sin variable objetivo:** los grupos y alertas son *hipótesis de estructura*, no verdades confirmadas ni órdenes automáticas de compra/venta.
- **Dependencia de la ventana temporal:** un análisis de seis o nueve meses puede cambiar de régimen ante crisis o cambios de tasa.
- **Pérdida de información en proyecciones:** un mapa PCA 2D del 67 %–70 % oculta cerca de un tercio de la varianza.
- **Calidad y origen de datos:** advertir faltantes imputados, activos excluidos y, en ejercicios académicos, si los datos son **simulados**.

### Adaptar el mensaje a cada audiencia del comité

Los mismos resultados interesan por razones distintas a cada silla de la mesa. Un buen analista mantiene **los mismos hechos y límites**, pero ajusta el énfasis:

| Audiencia | Qué necesita saber primero | Riesgo de comunicación a evitar |
|---|---|---|
| **Dirección General** | Recomendación principal, impacto esperado y riesgo reputacional | Ahogarla con fórmulas o detalles de librerías |
| **Área Comercial** | Qué perfiles son defendibles para clientes y qué no puede prometerse en un folleto | Dejar que una media del grupo se venda como «retorno garantizado» |
| **Unidad de Riesgos** | Concentración real, volatilidad, caídas extremas, liquidez y estabilidad (*bootstrap*) | Ocultar observaciones frontera o grupos inestables |
| **Cumplimiento y auditoría** | Trazabilidad del dato, supuestos, sesgos y prevención de fuga temporal | Presentar un rendimiento *a posteriori* como historial real |

## Recomendaciones para la decisión

Una recomendación vaga («seguir monitoreando el riesgo») no sirve para asignar presupuesto ni responsabilidades. Toda recomendación debe responder cinco preguntas (**QUÉ, QUIÉN, CUÁNDO, CÓMO SE MIDE y QUÉ PASA SI FALLA**):

:::{table} Ejemplo de tabla de recomendaciones accionables
:label: tbl-recomendaciones-ejemplo

| Prioridad | Acción concreta | Responsable | Plazo | Indicador / umbral de revisión |
|---:|---|---|---|---|
| **1** | Auditar los eventos de volumen de las alertas `Alta` (`S1T9`, `S9T9`) | Mesa de análisis sectorial | 48 horas | Confirmar noticia o error de dato |
| **2** | Revisar límites de exposición en el grupo `Rezagado` (`S7T9`, *drawdown* −39.2 %) | Unidad de Riesgos | Próximo comité | Reducción de peso si persiste bajo tesis |
| **3** | Recalibrar umbrales de Isolation Forest al cierre trimestral | Ciencia de datos | Trimestral | Precisión semanal y cumplimiento de SLA |
:::

### Cómo expresar incertidumbre sin perder claridad

Muchas veces los analistas dudan entre sonar demasiado seguros o demasiado vagos. Estas fórmulas verbales comunican rigor sin perder firmeza:

- En lugar de *«El modelo prueba que existen cuatro grupos reales»*, escribe: **«Con las métricas y el periodo analizados, la partición en cuatro perfiles resulta la más estable e interpretable.»**
- En lugar de *«S1T9 tiene fraude o manipulación»*, escribe: **«S1T9 presenta un pico de volumen inusual que justifica una revisión documental en 48 horas.»**
- En lugar de *«El portafolio por clúster siempre gana»*, escribe: **«En la evaluación fuera de muestra, la asignación por clúster redujo la volatilidad y la concentración frente a pesos iguales.»**

### Lista de revisión final antes de enviar la nota

- [ ] El título comunica la **decisión o hallazgo**, no el nombre del algoritmo.
- [ ] El primer párrafo resume la recomendación en máximo cuatro líneas.
- [ ] Cada afirmación importante se apoya en una cifra exacta tomada del tablero o tabla maestra.
- [ ] Existe una sección explícita de **límites del análisis**.
- [ ] Cada recomendación nombra acción, responsable, plazo e indicador de revisión.
- [ ] Todo cabe en **una sola página** legible sin reducir la fuente.

## Ejemplo resuelto: transformar una frase técnica en ejecutiva

| Versión técnica (evitar en comité) | Versión ejecutiva (clara y verificable) |
|---|---|
| «Corrimos `KMeans(n_clusters=4)` sobre $Z$ estandarizado con silueta `0.275` e `IsolationForest(contamination=0.10)`.» | «Las 100 acciones se organizan en cuatro perfiles claros; **10 concentraron alertas prioritarias** (4 Altas y 6 Medias), incluyendo dos eventos extremos de volumen (`10.3×` su mediana) que requieren revisión en 48 horas.» |
| «El mapa PCA solo captura 0.667 de varianza.» | «El mapa resume **dos tercios** del comportamiento total; por ello, las decisiones finales se validaron contra las **8 métricas completas** en la tabla de respaldo.» |

## Indicador breve de calidad de la nota

Podemos revisar una nota ejecutiva con una lista binaria de seis elementos (conclusión al inicio, $\le 3$ mensajes con cifras, mención explícita de límites, acciones con responsable y plazo, lenguaje libre de jerga innecesaria y extensión $\le 1$ página):

$$
Q_{\text{nota}} = \frac{\sum_{i=1}^{6} b_i}{6}
$$ (eq-calidad-nota)

donde $b_i \in \{0, 1\}$ vale `1` si la nota cumple el criterio $i$ y `0` en caso contrario.

## Actividad en equipo: reescribir una nota en 15 minutos

Toma los resultados del laboratorio de 100 tickers del [capítulo 15](cap-15-visualizacion-grupos-anomalias.md) y redacta un borrador de **máximo 250 palabras** (una cuartilla con espacios):

1. Escribe un titular que exprese la **decisión** o hallazgo central (no el nombre del algoritmo).
2. Incluye tres hallazgos numéricos y un párrafo corto con **dos límites honestos**.
3. Cierra con **dos acciones** indicando responsable y plazo.
4. Intercambia tu texto con otro equipo y califícalo con [](#eq-calidad-nota).

## Resumen

- La nota ejecutiva condensa todo el proyecto en **una página**: conclusión al inicio, tres hallazgos con evidencia, límites honestos y recomendaciones accionables.
- En aprendizaje no supervisado, **declarar los límites** protege tanto al comité como al analista.
- Una recomendación útil nombra **acción, responsable, plazo e indicador de seguimiento**.
- Traducir jerga técnica a impacto financiero hace que el análisis sea escuchado y utilizado.

## Ejercicios

**17.1.** Reescribe en una sola oración ejecutiva: «El bootstrap de 200 réplicas arrojó un Jaccard medio de 0.44 para G2 con 61 % de disolución».

**17.2.** Menciona dos consecuencias prácticas de omitir la sección de **límites del análisis** en una nota dirigida a un comité de inversión.

**17.3.** Convierte la recomendación vaga «monitorear las acciones volátiles» en una fila completa de tabla (prioridad, acción, responsable, plazo e indicador).

## Lecturas recomendadas

**Mitchell, M. et al. (2019).** Model Cards for Model Reporting. *Proceedings of FAT* '19*, 220–229. Cómo reportar resultados, supuestos y límites de un modelo con transparencia ante audiencias no técnicas.

**Suresh, H., y Guttag, J. (2021).** A Framework for Understanding Sources of Harm throughout the Machine Learning Life Cycle. *Proceedings of EAAMO '21*. Referencia útil para identificar y comunicar riesgos derivados de los datos y del uso del modelo.

**Gebru, T. et al. (2021).** Datasheets for datasets. *Communications of the ACM, 64*(12), 86–92. Buenas prácticas para documentar origen, cobertura y restricciones.

---

*Borrador elaborado con apoyo de inteligencia artificial a partir del programa oficial (V5799) y del enfoque de comunicación del curso. Pendiente de revisión final del Mtro. Arturo Emmanuel Sánchez Muñoz.*
