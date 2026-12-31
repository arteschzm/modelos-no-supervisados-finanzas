---
title: "Cap. 7. Clustering jerárquico y dendrogramas"
short_title: "7. Clustering jerárquico"
---

*Tema 2.2 del programa: vínculos y distancias (2.2.1); dendrogramas e interpretación (2.2.2).*

## La pregunta financiera

Un comité de riesgos tiene decenas de acciones en cartera y quiere saber cuáles se mueven juntas. No sabe cuántos grupos hay, y tampoco le basta una lista de grupos: quiere ver qué tan cerca está cada uno de los demás. **¿Cómo se construye un mapa de parecidos entre activos sin decidir de antemano cuántos grupos existen?**

Rosario Mantegna respondió una versión de esta pregunta en 1999. Tomó acciones de Estados Unidos, midió la correlación entre sus rendimientos, la convirtió en distancia y unió paso a paso a las más cercanas. El procedimiento no recibió etiquetas sectoriales y, aun así, el árbol resultante reunió en buena medida a las empresas por actividad económica {cite:p}`mantegna1999`.

:::{admonition} Al terminar este capítulo podrás
:class: tip
- Elegir una distancia y un vínculo de acuerdo con el problema financiero.
- Construir un árbol jerárquico a mano y en Python.
- Leer un dendrograma, decidir dónde cortarlo y explicar los límites de esa decisión.
:::

## Qué es el clustering jerárquico

El clustering jerárquico produce una secuencia de agrupamientos anidados. En un extremo, cada observación es su propio grupo; en el otro, todas forman uno solo. El árbol que registra ese recorrido se llama **dendrograma**.

Hay dos formas de construirlo:

- **Aglomerativa:** parte de $n$ grupos de un elemento y fusiona los dos más cercanos hasta que queda uno. Es la más usada y la que estudiamos aquí.
- **Divisiva:** parte de un solo grupo y lo separa poco a poco.

:::{table} K-means y clustering jerárquico aglomerativo
:label: tbl-comparacion

| Criterio | K-means | Jerárquico aglomerativo |
|---|---|---|
| Número de grupos | Se fija antes de correr | Se elige después, al cortar el árbol |
| Entrada | Coordenadas numéricas | Una matriz de distancias |
| Resultado | Una sola partición | Todas las particiones, de $n$ grupos a 1 |
| Reproducibilidad | Depende del punto de inicio | Con los mismos datos, distancia y vínculo, da el mismo árbol (salvo empates) |
| Escala | Miles o millones de observaciones | Cientos o pocos miles |
:::

En riesgo financiero solemos trabajar con decenas o cientos de activos. A esa escala, el costo de cómputo importa menos que poder explicar el resultado.

### El algoritmo en cuatro pasos

1. **Distancias.** Calcula la distancia entre cada par de observaciones.
2. **Fusión.** Une los dos grupos más cercanos.
3. **Actualización.** Calcula la distancia del grupo nuevo a los demás.
4. **Registro.** Anota la altura de la fusión y repite desde el paso 2.

Con $n$ observaciones siempre hay $n-1$ fusiones. Todo depende de dos decisiones: cómo medir la distancia entre dos **observaciones** y cómo medirla entre dos **grupos**.

## Primera decisión: la distancia

La distancia define qué significa que dos activos se parezcan.

:::{table} Distancias frecuentes en finanzas
:label: tbl-distancias

| Distancia | Fórmula | Uso típico |
|---|---|---|
| Euclidiana | $\sqrt{\sum_k (x_k-y_k)^2}$ | Perfiles estandarizados: volatilidad, beta, rendimiento |
| Manhattan | $\sum_k \lvert x_k-y_k\rvert$ | Perfiles donde un solo indicador extremo no debe dominar |
| Mahalanobis | $\sqrt{(x-y)^\top S^{-1}(x-y)}$ | Razones financieras correlacionadas entre sí |
| De correlación | $\sqrt{2(1-\rho)}$ | Series de rendimientos |
| Coseno | $1-\cos\theta$ | Composición de carteras, texto de reportes |
:::

:::{warning} Estandariza primero
Si usas distancia euclidiana con variables en escalas distintas, la de números más grandes decide los grupos. Un importe operado en millones de pesos borra por completo a una beta cercana a 1.
:::

### De correlación a distancia

Para agrupar activos por co-movimiento, partimos de la correlación $\rho$ entre sus rendimientos:

$$
d = \sqrt{2(1-\rho)}
$$ (eq-dist-corr)

Con $\rho=1$ la distancia es 0; con $\rho=0$ es 1.41; con $\rho=-1$ es 2, la máxima posible. Esta transformación es proporcional a la distancia euclidiana entre rendimientos estandarizados, así que cumple las propiedades de una métrica. La expresión más simple $1-\rho$ no siempre cumple la desigualdad del triángulo.

## Segunda decisión: el vínculo

El **vínculo** indica cómo medir la distancia entre dos grupos que ya tienen varios integrantes.

:::{table} Los cuatro vínculos principales
:label: tbl-vinculos

| Vínculo | Distancia entre grupos | Riesgo principal | Úsalo cuando… |
|---|---|---|---|
| Simple | La del par más cercano | Encadenamiento: un activo puente une grupos distintos | Exploras la red de relaciones o buscas atípicos |
| Completo | La del par más lejano | Un atípico retrasa las fusiones | Exiges grupos compactos |
| Promedio | La media de todos los pares | Interpretación geométrica menos directa | No tienes una razón fuerte para otro |
| Ward | El aumento de la variación interna | Supone distancia euclidiana; tiende a equilibrar tamaños | Segmentas clientes o emisoras en grupos comparables |
:::

## Ejemplo resuelto: cinco activos

Tenemos dos bancos (BA, BB), dos tecnológicas (TA, TB) y una minera (MI). Las correlaciones son ilustrativas.

| $\rho$ | BA | BB | TA | TB | MI |
|---|---|---|---|---|---|
| **BA** | 1 | | | | |
| **BB** | 0.85 | 1 | | | |
| **TA** | 0.45 | 0.42 | 1 | | |
| **TB** | 0.40 | 0.38 | 0.80 | 1 | |
| **MI** | 0.30 | 0.25 | 0.20 | 0.22 | 1 |

**Paso 1. Convertir a distancias.** Con [](#eq-dist-corr), la distancia entre los bancos es $\sqrt{2(1-0.85)}=0.548$. Al repetirlo con cada par:

| $d$ | BA | BB | TA | TB | MI |
|---|---|---|---|---|---|
| **BA** | 0 | | | | |
| **BB** | **0.548** | 0 | | | |
| **TA** | 1.049 | 1.077 | 0 | | |
| **TB** | 1.095 | 1.114 | **0.632** | 0 | |
| **MI** | 1.183 | 1.225 | 1.265 | 1.249 | 0 |

**Paso 2. Fusionar con vínculo promedio.**

| Fusión | Se unen | Altura | Por qué |
|---|---|---|---|
| 1 | BA y BB | 0.548 | Es la menor distancia de la tabla |
| 2 | TA y TB | 0.632 | Es la menor de las que quedan |
| 3 | Bancos y tecnológicas | 1.084 | Promedio de 1.049, 1.095, 1.077 y 1.114 |
| 4 | Los cuatro y MI | 1.230 | Promedio de 1.183, 1.225, 1.265 y 1.249 |

**Paso 3. Interpretar.** La minera se une al final: es el activo que menos se mueve con los demás y, por lo tanto, un candidato a diversificar.

## Cómo leer un dendrograma

:::{figure} figuras/cap-07-dendrograma-cinco-activos.png
:label: fig-cinco-activos
:alt: Dos dendrogramas de los mismos cinco activos. Con vínculo promedio la minera se une al final. Con Ward la minera se une primero a los bancos.
:width: 100%

Los mismos cinco activos con vínculo promedio y con Ward. La línea punteada corta el árbol en tres grupos.
:::

- **Hojas:** cada una es un activo.
- **Altura:** cada unión se dibuja a la distancia a la que ocurrió. Es la información más importante del árbol.
- **Corte:** una línea horizontal forma tantos grupos como ramas cruza. En $h=0.9$ hay tres: bancos, tecnológicas y minera.
- **Orden horizontal:** es arbitrario. Cada unión puede girar sin que cambie el árbol.

La [](#fig-cinco-activos) también muestra que el vínculo cambia la historia. Con promedio, la minera queda sola hasta el final; con Ward, se une antes a los bancos. Con tres grupos ambos coinciden, pero con dos grupos ya no.

### Dónde cortar

Conviene usar tres criterios juntos:

1. **El mayor salto de altura.** En el ejemplo, la altura pasa de 0.632 a 1.084. Ese salto de 0.452 es el mayor y sugiere tres grupos.
2. **Validación interna.** Compara la silueta para varios números de grupos, como en el [capítulo 6](cap-06-clustering-particional.md).
3. **Sentido de negocio.** El corte sirve si el comité puede nombrar los grupos y tomar una decisión distinta para cada uno.

### Qué tan fiel es el árbol

La **correlación cofenética** compara las distancias originales con las alturas a las que el árbol une cada par. Cerca de 1, el árbol conserva bien las distancias. En el ejemplo es 0.995 con promedio y 0.942 con Ward.

Un valor alto dice que el árbol resume bien las distancias. No dice que los grupos sean reales ni que sean útiles.

:::{admonition} Cuatro errores frecuentes
:class: warning

| Se dice… | Lectura correcta |
|---|---|
| «Están juntos en el eje, se parecen» | Solo cuenta la altura del nodo que los une |
| «La altura mide lo raro de un activo» | Mide la distancia entre dos grupos al fusionarse |
| «El árbol prueba que hay tres grupos» | Siempre se obtiene un árbol, aun con datos sin estructura |
| «El resultado es estable» | Puede cambiar con el periodo, la distancia y el vínculo |
:::

## Laboratorio en Python

El cuaderno completo está aquí: {download}`cap-07-clustering-jerarquico.ipynb <../cuadernos/cap-07-clustering-jerarquico.ipynb>`. Puedes abrirlo en Google Colab con **Archivo → Subir cuaderno**.

Usamos seis personas descritas por sus años de experiencia laboral y su número de empleos, un ejemplo pequeño que permite revisar cada resultado a mano.

**1. Datos y librerías.**

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.cluster.hierarchy import linkage, dendrogram, fcluster, cophenet
from scipy.spatial.distance import pdist

nombres = ["P0", "P1", "P2", "P3", "P4", "P5"]
datos = np.array([(3, 6), (5, 7), (8, 1), (9, 1), (10, 4), (11, 5)])
```

**2. Distancias.** `pdist` calcula la distancia de cada par y la entrega en el formato que espera `linkage`.

```python
distancias = pdist(datos, metric="euclidean")
```

**3. Árbol.** Cada renglón de `Z` es una fusión: los dos grupos que se unen, la altura y el tamaño del grupo nuevo.

```python
Z = linkage(distancias, method="single")
pd.DataFrame(Z, columns=["Grupo A", "Grupo B", "Altura", "Tamaño"]).round(3)
```

| Fusión | Grupo A | Grupo B | Altura | Tamaño |
|---|---|---|---|---|
| 0 | 2 | 3 | 1.000 | 2 |
| 1 | 4 | 5 | 1.414 | 2 |
| 2 | 0 | 1 | 2.236 | 2 |
| 3 | 6 | 7 | 3.162 | 4 |
| 4 | 8 | 9 | 5.831 | 6 |

Los números del 6 en adelante son grupos ya formados: el 6 es {P2, P3}, el 7 es {P4, P5} y el 8 es {P0, P1}.

**4. Dendrograma y corte.**

```python
corte = 3
dendrogram(Z, labels=nombres, color_threshold=corte)
plt.axhline(corte, color="black", linestyle="--")
plt.ylabel("Distancia de fusión")
plt.show()

grupos = fcluster(Z, t=corte, criterion="distance")
print(dict(zip(nombres, grupos.tolist())))
```

```text
{'P0': 1, 'P1': 1, 'P2': 2, 'P3': 2, 'P4': 3, 'P5': 3}
```

:::{figure} figuras/cap-07-dendrograma-laboratorio.png
:label: fig-laboratorio
:alt: Dendrograma de seis personas con un corte en 3 que forma tres parejas.
:width: 80%

Con el corte en 3 se forman tres parejas. El mayor salto, de 3.162 a 5.831, sugeriría dos grupos.
:::

El salto sugiere dos grupos y la lectura del negocio puede preferir tres: alta rotación (P0, P1), permanencia (P2, P3) y trayectoria mixta (P4, P5). Hay que decir cuál criterio se usó y por qué.

**5. Comparar distancias y vínculos.**

```python
for metrica in ["euclidean", "cosine"]:
    for vinculo in ["single", "complete", "average"]:
        d = pdist(datos, metric=metrica)
        c, _ = cophenet(linkage(d, method=vinculo), d)
        print(f"{metrica:10} {vinculo:9} {c:.3f}")
```

```text
euclidean  single    0.958
euclidean  complete  0.959
euclidean  average   0.962
cosine     single    0.847
cosine     complete  0.849
cosine     average   0.849
```

:::{warning} `linkage` necesita distancias, no similitudes
Si le das a `linkage` una matriz cuadrada de similitudes, no la interpreta como tal: toma cada renglón como si fueran coordenadas y calcula distancias euclidianas entre renglones. El código corre sin fallar, pero responde otra pregunta. Convierte primero la similitud en distancia ($1-\cos\theta$) o usa `pdist(datos, metric="cosine")`.
:::

## Caso: el árbol que no veía cuatro grupos

*La empresa, las emisoras y las cifras son ficticias.*

Operadora Tapatía de Fondos agrupó 48 emisoras con K-means en cuatro perfiles. Uno de ellos, G2, reunía siete emisoras «defensivas de alto retorno», y el área comercial ya preparaba un fondo basado en él. Antes de firmar, la directora de Análisis Cuantitativo pidió un clustering jerárquico sobre las mismas variables estandarizadas.

:::{table} Últimas fusiones con vínculo de Ward
:label: tbl-otf-ward

| Número de grupos | Altura | Grupos que se fusionan |
|---|---|---|
| 7 → 6 | 4.1 | Dos subgrupos de G3 |
| 6 → 5 | 4.9 | Dos subgrupos de G1 |
| 5 → 4 | 6.0 | Dos subgrupos de G4 |
| 4 → 3 | 7.1 | G2 con G3 |
| 3 → 2 | 13.8 | G1 con (G2 y G3) |
| 2 → 1 | 18.2 | Todos con G4 |
:::

:::{table} Tres vínculos al cortar en cuatro grupos
:label: tbl-otf-vinculos

| Vínculo | Tamaños | Coincidencia con K-means (ARI) | Correlación cofenética |
|---|---|---|---|
| Ward | 14 / 5 / 19 / 10 | 0.62 | 0.69 |
| Completo | 15 / 9 / 16 / 8 | 0.55 | 0.66 |
| Simple | 45 / 1 / 1 / 1 | 0.04 | 0.58 |
:::

El **ARI** (índice de Rand ajustado) mide cuánto coinciden dos agrupamientos: vale 1 si son idénticos y ronda 0 si coinciden solo por azar.

**Para discutir en equipo:**

1. ¿Dónde cortarías el árbol de Ward y cuántos grupos obtienes?
2. ¿Qué implica para el fondo que la fusión de cuatro a tres grupos sea la de G2 con G3?
3. ¿Por qué el vínculo simple dejó 45 emisoras juntas y tres aisladas? ¿Para qué sirve, aun así, ese resultado?
4. ¿Basta la correlación cofenética más alta para elegir el vínculo?

El caso completo se retoma en el [capítulo 10](cap-10-aplicacion-financiera-2.ipynb), con la prueba de estabilidad y la decisión del comité.

## Resumen

- El clustering jerárquico entrega un árbol con todas las particiones; el número de grupos se elige después.
- La distancia define qué significa parecerse. Para rendimientos se usa $\sqrt{2(1-\rho)}$.
- El vínculo define la forma de los grupos: simple encadena, completo compacta, promedio equilibra ambos y Ward busca poca variación interna.
- En el dendrograma se leen alturas, no posiciones.
- El corte combina saltos de altura, validación y sentido de negocio. El árbol orienta la decisión, no la toma.

## Ejercicios

**7.1.** Dos fondos tienen una correlación de 0.68 entre sus rendimientos. Calcula su distancia con [](#eq-dist-corr). ¿Están más cerca que BA y TA en el ejemplo resuelto?

**7.2.** Repite las cuatro fusiones del ejemplo de cinco activos con vínculo completo. ¿Cambian los grupos, las alturas o ambos?

**7.3.** En el laboratorio, estandariza los datos con `StandardScaler` y construye de nuevo el árbol con distancia euclidiana y vínculo simple. ¿Entre qué alturas debe quedar el corte para obtener tres grupos?

**7.4.** Un analista afirma: «Mi árbol tiene cofenética de 0.95, así que los cuatro grupos existen». Escribe una respuesta de tres renglones.

## Lecturas recomendadas

**Mantegna, R. N. (1999).** Hierarchical structure in financial markets. *The European Physical Journal B, 11*, 193–197. Origen de la distancia de correlación para acciones.

**López de Prado, M. (2016).** Building diversified portfolios that outperform out of sample. *The Journal of Portfolio Management, 42*(4), 59–69. Usa el árbol jerárquico para repartir capital.

**Hastie, T., Tibshirani, R., y Friedman, J. (2009).** *The elements of statistical learning* (2.ª ed.). Springer. Sección 14.3, análisis de conglomerados.

---

*Elaboración del Mtro. Arturo Emmanuel Sánchez Muñoz, Universidad de Guadalajara, a partir de sus clases, cuadernos y casos. La estructura, la redacción y el código se trabajaron con apoyo de inteligencia artificial.*
