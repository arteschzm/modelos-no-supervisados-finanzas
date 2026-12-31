---
title: "Introducción. Descubrir estructura cuando no hay etiquetas"
short_title: Introducción
---

Una empresa de eventos musicales tiene los datos de más de 2,500 asistentes. Sabe cuánto vendió, pero no qué tipos de consumidores tiene. Nadie le ha dicho cuáles son los grupos correctos, ni siquiera si existen. ¿Puede descubrirlos en sus propios datos?

En finanzas la situación es muy común. No hay una lista oficial de «perfiles de riesgo» de las emisoras, y casi nunca sabemos de antemano cuáles transacciones son raras. Para eso sirven los modelos no supervisados.

## Qué es el aprendizaje no supervisado

:::{table} Tres formas de aprender de los datos
:label: tbl-aprendizaje

| Tipo | Qué recibe | Ejemplo financiero |
|---|---|---|
| Supervisado | Datos con la respuesta conocida | Predecir si un crédito se pagará, con créditos ya concluidos |
| **No supervisado** | Datos sin respuesta | Encontrar grupos de clientes con hábitos parecidos |
| Por refuerzo | Recompensas por sus acciones | Aprender una regla para ejecutar órdenes de compra |
:::

Este libro estudia tres tareas:

- **Agrupar** observaciones parecidas (*clustering*).
- **Resumir** muchas variables en pocas (reducción de dimensión).
- **Señalar** lo que se comporta de forma inusual (detección de anomalías).

## La idea central del libro

:::{important} Un grupo es una hipótesis, no una respuesta
El algoritmo siempre entrega un resultado, aunque los datos no tengan estructura. Nuestro trabajo es preguntar si ese resultado se sostiene, qué significa y qué decisión permite tomar.
:::

Como no hay una respuesta correcta para comparar, la confianza se construye de otra manera: con datos bien preparados, resultados que se repiten al cambiar un poco las condiciones, sentido financiero y límites declarados.

## El recorrido

| Parte | Pregunta |
|---|---|
| I. Preparación de datos | ¿Podemos confiar en los datos? |
| II. Agrupamiento | ¿Qué perfiles hay y para qué sirven? |
| III. Dimensión y anomalías | ¿Qué mueve a los datos y qué se sale de lo normal? |
| IV. Tablero y reporte | ¿Cómo lo explicamos para que alguien decida? |

## Antes de pasar al capítulo 1

Piensa en un conjunto de datos financieros que te interese y escribe una pregunta que **no** tenga una respuesta ya registrada en los datos. Consérvala: volverás a ella en cada aplicación financiera.
