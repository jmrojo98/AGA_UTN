---
title: Relaciones entre soluciones de AX=B y AX=0, variables libres
unidad: Unidad 4 - Sistemas de ecuaciones
tema: Relaciones entre soluciones de AX=B y AX=0, variables libres
fuente: AGA FRBA UTN
estado: fuente_original_convertida
ultima_revision: '2026-05-09'
url_original: https://aga.frba.utn.edu.ar/relaciones-entre-soluciones-de-axb-y-ax0-variables-libres/
fecha_extraccion: '2026-05-09'
---

# Relaciones entre soluciones de AX=B y AX=0, variables libres

## Espacio solución de un sistema homogéneo

Consideremos un **sistema homogéneo** \(AX\; = \;0\), con \(A \in {\mathbb{R}^{mxn}}\).

Sea \({S\_h} = \left\{ {\;X \in {\mathbb{R}^{nx1}}\;:AX = \;0\;} \right\}\), el [conjunto solución](https://es.wikipedia.org/wiki/Conjunto_de_soluciones_(matem%C3%A1ticas)) del sistema.

1) \(X\; = \;0\) pertenece a \({S\_h}\) (solución trivial del sistema).

2) Sean \({X\_1}\) y \({X\_2}\) soluciones del sistema.

\(A\left( {{X\_1}\; + \;{X\_2}} \right) = \;A{X\_1}\; + \;A{X\_2} = 0\; \Rightarrow \;{X\_1}\; + \;{X\_2}\) también es solución

3) Sea \(X\) una solución, y \(k\) un número real.

\(A\left( {kX} \right)\; = k\left( {AX} \right) = k0 = 0\) \(kX\) también es solución

Por lo tanto:

El conjunto solución de un sistema homogéneo \(AX\; = \;0\) (con \(A \in {\mathbb{R}^{mxn}}\)) es un [subespacio](https://aga.frba.utn.edu.ar/espacios-y-subespacios-vectoriales/) de \({\mathbb{R}^{nx1}}\).

Si el sistema (homogéneo) es compatible determinado, la única solución es la trivial. En ese caso, \(dim\left( {{S\_h}} \right)\; = \;0\)

¿De qué dependerá la [dimensión](https://aga.frba.utn.edu.ar/conjunto-generador-li-y-ld-base-dimension/) de \({S\_h}\) para una matriz \(A\) dada?

###### Ejercicio para el lector 1

Dado el sistema homogéneo cuya matriz de coeficientes es

\[A = \left( {\begin{array}{\*{20}{c}}1&1&1&0\\1&0&{ – 1}&1\\0&3&6&k\end{array}} \right)\]

a) Determinar la dimensión del espacio solución y el rango de \(A\) de acuerdo con los valores de \(k\).

b) Para \(k\; = \;0\) hallar una base del espacio solución.

### Propiedad

Sea \({S\_h}\) el espacio solución del sistema homogéneo \(AX = 0\), con \(A \in {\mathbb{R}^{mxn}}\). Puede demostrarse que:

\[dim\left( {{S\_h}} \right)\; = \;n\;–\;rg\left( A \right)\]

Les pedimos que comprueben esta propiedad en el ejercicio resuelto previamente.

Nota: El conjunto solución de un sistema homogéneo \(AX = 0\) se denomina **espacio nulo** de la matriz A.

## Relación entre las soluciones de \(AX = B\) y \(AX = 0\)

Consideremos los siguientes sistemas de ecuaciones:

![sistema de ecuaciones homogeneo](https://aga.frba.utn.edu.ar/wp-content/uploads/2016/09/092316_2150_Relacionese1.png "sistema de ecuaciones homogeneo")

Resolvemos primero el sistema de ecuaciones original:

\[\left\{ {\begin{array}{\*{20}{c}}{2x – y + z = 4}\\{ – x + 2y – z = 3}\end{array}} \right.\; \Rightarrow \;\;\;\left\{ {\begin{array}{\*{20}{c}}{ – 6 + 4y – 2z – y + z = 4}\\{x = 2y – z – 3}\end{array}} \right.\; \Rightarrow \;\;\left\{ {\begin{array}{\*{20}{c}}{z = – 10 + 3y}\\{x = – y + 7}\end{array}} \right.\]

Luego el conjunto solución es:

\[\left( {x,y,z} \right) = \left( { – y + 7,\;\;\;y\;\;,\; – 10 + 3y} \right) = y\left( { – 1,1,3} \right) + \left( {7,0, – 10} \right)\]

\[S = \left\{ {\left( {x,y,z} \right) \in {\mathbb{R}^3}\;|\;\;\left( {x,y,z} \right) = \lambda \left( { – 1,1,3} \right) + \left( {7,0, – 10} \right)} \right\}\]

Geométricamente, el conjunto solución es una recta que no pasa por el origen.

Resolvamos ahora el sistema homogéneo asociado:

\[\left\{ {\begin{array}{\*{20}{c}}{2x – y + z = 0}\\{ – x + 2y – z = 0}\end{array}} \right.\; \Rightarrow \;\;\left\{ {\begin{array}{\*{20}{c}}{4y – 2z – y + z = 0}\\{x = 2y – z}\end{array}} \right.\; \Rightarrow \;\;\left\{ {\begin{array}{\*{20}{c}}{z = 3y}\\{x = – y}\end{array}} \right.\]

Luego el conjunto solución es:

\[\left( {x,y,z} \right) = \left( { – y,y,3y} \right) = y\left( { – 1,1,3} \right)\]

\[{S\_h} = \left\{ {\left( {x,y,z} \right)|\;\left( {x,y,z} \right) = \lambda \left( { – 1,1,3} \right)} \right\}\]

Se trata de una recta paralela a la anterior, que pasa por el origen.

Notemos que tal como establecimos previamente, el conjunto solución de un sistema homogéneo es un subespacio.

¿Qué relación existe entre los conjuntos solución del sistema original y de su homogéneo asociado?

En la siguiente gráfica se muestran las soluciones de los sistemas. En naranja la recta solución del sistema no homogéneo, y en violeta la recta solución del sistema homogéneo:

![Imagen](https://aga.frba.utn.edu.ar/wp-content/uploads/2016/09/092316_2150_Relacionese2.png)

Son dos rectas paralelas: la recta que es solución del sistema homogéneo pasa por el origen y la recta que es solución del sistema no homogéneo no pasa por el origen.

Observamos que:

![soluciones de sistema homogeneo y sistema no homogeneo](https://aga.frba.utn.edu.ar/wp-content/uploads/2016/09/soluciones-de-sistema-homogeneo-y-sistema-no-homogeneo.png)

\[ \Rightarrow \;\;S = {S\_h} + {X\_p}\]

A continuación veremos un conjunto de propiedades que permiten generalizar este resultado para un sistema de ecuaciones lineales \(AX = B\) con \(A \in {\mathbb{R}^{m \times n}},\;\;B \in {\mathbb{R}^{m \times 1}}\):

#### Propiedad 1

**La diferencia de dos soluciones particulares es solución del sistema homogéneo asociado.**

Si \({X\_1}\) y \({X\_2}\) son dos soluciones particulares del sistema \(AX = B\), entonces se cumple que:

\[A{X\_1} = B\]

\[A{X\_2} = B\]

Restando miembro a miembro:

\[A{X\_1} – A{X\_2} = 0\]

\[ \Rightarrow \;A\left( {{X\_1} – {X\_2}} \right) = 0\]

Por lo tanto \({X\_1} – {X\_2}\) es solución de \(AX = 0\)

#### Propiedad 2

**La suma de una solución particular de** \(AX = B\) **y una solución del homogéneo asociado, es solución de** \(AX = B\)**.**

Sean:

- \({X\_p}\) una solución particular de \(AX = B\)
- \({X\_h}\) una solución del sistema homogéneo asociado.

Queremos probar que \(\left( {{X\_p} + {X\_h}} \right)\) es solución de \(AX = B\)

\[A\left( {{X\_p} + {X\_h}} \right) = A{X\_p} + A{X\_h} = B + 0 = B\]

#### Propiedad 3

En la propiedad anterior habíamos probado que \(\left( {{X\_p} + {X\_h}} \right)\) es solución de \(AX = B\). Recíprocamente:

**Cualquier solución del sistema** \(AX = B\) **puede expresarse como** \({X\_p} + {X\_h}\)**, siendo** \({X\_p}\) **una solución particular del sistema y** \({X\_h}\) **una solución del homogéneo asociado.**

Sea \(X\) una solución del sistema \(AX = B\), entonces:

\[X = \left( {X – {X\_p}} \right) + {X\_p}\]

Por propiedad 1, \(\left( {X – {X\_p}} \right)\) es solución del homogéneo asociado, por lo tanto:

\[X = {X\_h} + {X\_p}\]

A partir de las propiedades 2 y 3 se deduce que:

**El conjunto solución de un sistema** \(AX = B\) **puede expresarse como suma de una solución particular y la solución del sistema homogéneo asociado.**\[S = {X\_p} + {S\_h} = \left\{ {{X\_p} + {X\_h}\;\;:\;{X\_h} \in {S\_h}\;} \right\}\]

###### Ejemplo 1

Consideremos el siguiente sistema de ecuaciones lineales no homogéneo:

\[\left\{ {\begin{array}{\*{20}{c}}{x + y – z = 2}\\{ – y + z = 1}\\{2x + y – z = 5}\end{array}} \right.\;\]

Resolviendo resulta:

\[ \Rightarrow \left\{ {\begin{array}{\*{20}{c}}{z = 1 + y}\\{x = 3}\end{array}} \right.\;\]

El conjunto solución es:

\[\left( {x,y,z} \right) = \left( {\;\;\;3\;,\;y,\;\;\;1 + y\;} \right) = \left( {3,0,1} \right) + y\left( {0,1,1} \right)\]

\[S = \left\{ {\left( {x,y,z} \right) \in {\mathbb{R}^3}\;\;|\;\;\left( {x,y,z} \right) = \lambda \left( {0,1,1} \right) + \left( {3,0,1} \right)} \right\}\]

Según la propiedad vista anteriormente \({S\_h} = \left\{ {\lambda \left( {0,1,1} \right)} \right\}\) es solución del sistema homogéneo asociado y \({X\_p} = \left( {3,0,1} \right)\) es una solución particular del sistema no homogéneo.

###### Ejemplo 2

Retomemos el sistema de ecuaciones que trabajamos en un ejemplo anterior:

\[\left\{ {\begin{array}{\*{20}{c}}{{x\_1} + {x\_2} + {x\_4} = 3}\\{{x\_3} – {x\_4} = 2}\\{{x\_1} + {x\_2} – {x\_3} + 2{x\_4} = 1}\end{array}} \right.\]

Habíamos llegado al siguiente conjunto solución:

\[S = \left\{ {\left( {{x\_1},{x\_2},{x\_3},{x\_4}} \right) = \left( {3 – {x\_4} – {x\_2},{x\_2},2 + {x\_4},{x\_4}} \right)\;\;\;,\;{\rm{\;\;con\;\;}}\;{x\_2},{x\_4} \in \mathbb{R}} \right\}\]

Observemos que el conjunto solución puede expresarse de la siguiente forma:

\[\left( {{x\_1},{x\_2},{x\_3},{x\_4}} \right) = \color{#A0F}{{x\_2}\left( { – 1,1,0,0} \right) + {x\_4}\left( { – 1,0,1,1} \right)} + \color{red}{\left( {3,0,2,0} \right)}\]

Dejamos a cargo del lector comprobar que:

- \(\color{red}{\left( {3,0,2,0} \right)}\) es solución del sistema
- \(\color{#A0F}{\left( { – 1,1,0,0} \right)\;\;{\rm{y\;\;}}\;\left( { – 1,0,1,1} \right)}\)
  son soluciones del sistema homogéneo asociado \(AX = 0\)

![relacion entre soluciones de sistema homogeneo y no homogeneo](https://aga.frba.utn.edu.ar/wp-content/uploads/2016/09/relacion-entre-soluciones-de-sistema-homogeneo-y-no-homogeneo.png)

\[S = {\color{#A0F}{S\_h}} + {\color{red}{X\_p}}\]

## Número de variables libres de un sistema

Recordemos que:

El sistema \(AX = B\) es compatible \( \Leftrightarrow \) \(b \in Col\left( A \right)\) \( \Leftrightarrow \) \(rg\left( A \right) = rg\left( {A’} \right)\)

Supongamos que \(B \in Col\left( A \right)\), es decir que el sistema es compatible, ¿Cuántas soluciones tiene?

Sea \(rg\left( A \right) = rg\left( {A’} \right) = r\)

Si \(n\) es el número de incógnitas, puede demostrarse que:

- Si \(r = n\), el sistema tiene solución única (SCD)
- Si \(r < n\), el sistema admite infinitas soluciones (SCI), con \(n – r\) variables libres

Observación: El número de variables libres es igual a la dimensión del espacio solución del sistema homogéneo asociado.

###### Ejemplo

Analizar cada uno de los siguientes sistemas de ecuaciones, e indicar el número de variables libres.

a) \(\left\{ {\begin{array}{\*{20}{c}}{x + y + z = 0}\\{x – y = 1}\\{z = 3}\end{array}} \right.\)

b) \(\left\{ {\begin{array}{\*{20}{c}}{x + y + z = 0}\\{x – y = 1}\\{2x + z = 1}\end{array}} \right.\)

c) \(\left\{ {\begin{array}{\*{20}{c}}{{x\_1} + {x\_2} + {x\_3} + {x\_4} = 1}\\{{x\_2} – {x\_4} = 0}\\{{x\_1} + {x\_3} + 2{x\_4} = 1}\end{array}} \right.\)

###### Resolución

**Ítem a**

\[\left\{ {\begin{array}{\*{20}{c}}{x + y + z = 0}\\{x – y = 1}\\{z = 3}\end{array}} \right.\]

Realicemos el análisis a partir del rango de \(A\) y de \(A’\):

\[\left( {\begin{array}{\*{20}{c}}1&1&1&0\\1&{ – 1}&0&1\\0&0&3&3\end{array}} \right)\mathop \to \limits\_{{F\_2} \to {F\_2} – {F\_1}} \left( {\begin{array}{\*{20}{c}}1&1&1&0\\0&{ – 2}&{ – 1}&1\\0&0&3&3\end{array}} \right)\]

Como \(rg\left( A \right) = rg\left( {A’} \right) = n = 3\) entonces el sistema es SCD. No hay variables libres.

**Ítem b**

\[\left\{ {\begin{array}{\*{20}{c}}{x + y + z = 0}\\{x – y = 1}\\{2x + z = 1}\end{array}} \right.\]

Escalonamos \(A’\) para hallar \(rg\left( A \right)\) y :

\[\;\;\left( {\begin{array}{\*{20}{c}}1&1&1&0\\1&{ – 1}&0&1\\2&0&1&1\end{array}} \right)\mathop \to \limits\_{\begin{array}{\*{20}{c}}{{F\_2} \to {F\_2} – {F\_1}}\\{{F\_3} \to {F\_3} – 2{F\_1}}\end{array}} \left( {\begin{array}{\*{20}{c}}1&1&1&0\\0&{ – 2}&{ – 1}&1\\0&{ – 2}&{ – 1}&1\end{array}} \right)\mathop \to \limits\_{{F\_3} \to {F\_3} – {F\_2}} \left( {\begin{array}{\*{20}{c}}1&1&1&0\\0&{ – 2}&{ – 1}&1\\0&0&0&0\end{array}} \right)\]

Al escalonar \(A’\) se elimina una de las filas. Luego:

\[rg\left( A \right) = rg\left( {A’} \right) = 2\;\;\;\;\;{\rm{y\;\;}}\;\;\;\;n = 3 \Rightarrow \;\;SCI\;con\;una\;variable\;libre\]

Le proponemos al lector: hallar el conjunto solución, comprobar que el sistema es un SCI con una variable libre, e indicar una base de \({S\_h}\).

**Ítem c**

\[\left\{ {\begin{array}{\*{20}{c}}{{x\_1} + {x\_2} + {x\_3} + {x\_4} = 1}\\{{x\_2} – {x\_4} = 0}\\{{x\_1} + {x\_3} + 2{x\_4} = 1}\end{array}} \right.\]

Escalonamos \(A’\) para hallar \(rg\left( A \right)\) y :

\[\left( {\begin{array}{\*{20}{c}}1&1&1&1&1\\0&1&0&{ – 1}&0\\1&0&1&2&1\end{array}} \right)\mathop \to \limits\_{{F\_3} \to {F\_3} – {F\_1}} \left( {\begin{array}{\*{20}{c}}1&1&1&1&1\\0&1&0&{ – 1}&0\\0&{ – 1}&0&1&0\end{array}} \right)\mathop \to \limits\_{{F\_3} – {F\_3} + {F\_2}} \left( {\begin{array}{\*{20}{c}}1&1&1&1&1\\0&1&0&{ – 1}&0\\0&0&0&0&0\end{array}} \right)\]

\[rg\left( A \right) = rg\left( {A’} \right) = 2\;\;{\rm{y}}\;\;\;n = 4\;\; \Rightarrow \;SCI\;con\;dos\;variables\;libres.\]

Le proponemos al lector: hallar el conjunto solución, comprobar que el sistema es un SCI con dos variables libres, e indicar una base de \({S\_h}\).

###### EPL 2

Dado el siguiente sistema de ecuaciones:

\[\left\{ {\begin{array}{\*{20}{c}}{{x\_1} + 2{x\_3} + {x\_4} = 5}\\{{x\_1} + {x\_2} + 3{x\_3} – {x\_4} = 1}\\{{x\_2} + {x\_3} + h{x\_4} = k}\end{array}} \right.\]

1) Analizar el rango de \(A\) (matriz de coeficientes) de acuerdo con el valor de \(h\).

Indicar en cada caso cuál es la dimensión del sistema homogéneo asociado.

2) Para \(h = – 2\) obtener los valores de \(k\) para los cuales el sistema es compatible.

Resolver el sistema y expresar \(S = {X\_p} + {S\_h}\).

Obtener una base de \({S\_h}\).

## Resumen

Sea el sistema de ecuaciones \(AX = B\), con \(A \in {\mathbb{R}^{m \times n}}\;\;,\;\;\;X \in {\mathbb{R}^{n \times 1}}\;\;,\;\;B \in {\mathbb{R}^{m \times 1}}\), cuya matriz ampliada es:

\[A’ = \left( {{A\_1}\;\;\;\;{A\_2}\;\;\;{A\_3}\;\; \ldots \;\;\;{A\_n}\;\;\;\;B} \right)\]

El siguiente esquema resume el análisis de compatibilidad que realizamos previamente:

![analisis de compatibilidad de un sistema de ecuaciones](https://aga.frba.utn.edu.ar/wp-content/uploads/2016/09/analisis-de-compatibilidad-de-un-sistema-de-ecuaciones.png "analisis de compatibilidad de un sistema de ecuaciones")

En el caso particular de un sistema homogéneo \(AX = 0\):

![analisis de compatibilidad de un sistema homogeneo](https://aga.frba.utn.edu.ar/wp-content/uploads/2016/09/analisis-de-compatibilida-de-un-sistema-homogeneo.png)
