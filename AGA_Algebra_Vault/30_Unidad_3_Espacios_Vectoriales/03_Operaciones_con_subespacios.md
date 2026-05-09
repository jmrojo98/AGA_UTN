---
title: Operaciones con subespacios
unidad: Unidad 3 - Espacios vectoriales
tema: Operaciones con subespacios
fuente: AGA FRBA UTN
estado: fuente_original_convertida
ultima_revision: '2026-05-09'
url_original: https://aga.frba.utn.edu.ar/operaciones-con-subespacios/
fecha_extraccion: '2026-05-09'
---

# Operaciones con subespacios

## Intersección

Sean \(S\) y \(T\) [subespacios](https://aga.frba.utn.edu.ar/espacios-y-subespacios-vectoriales/#Subespacios_vectoriales) del mismo [espacio vectorial](https://aga.frba.utn.edu.ar/espacios-y-subespacios-vectoriales/#Definicion_de_espacio_vectorial) \(V\). Definimos la intersección como sigue:

\(S \cap T = \left\{ {v \in V\;:\;v \in S\;\; \wedge \;\;v \in T} \right\}\;\)     intersección de subespacios

### Propiedad

\(S \cap T\) es subespacio de \(V\)

###### Demostración

1. \({0\_V} \in S \wedge {0\_V} \in T \Rightarrow {0\_V} \in S \cap T\)

2. Consideremos \(u,\;v\; \in \;S \cap T\;\;\;\;\)

\[ \Rightarrow \;\;\;u \in S\;\;\; \wedge \;\;\;u \in T\;\;\;\; \wedge \;\;\;v \in S\;\;\;\; \wedge \;\;\;\;v \in T\]
\[u \in S\;\;\; \wedge \;\;\;\;v \in S\;\; \Rightarrow \;\;\;\;\;u + v \in S\;\;\;\left[ 1 \right]\]
\[u \in T\;\;\; \wedge \;\;\;\;v \in T\;\; \Rightarrow \;\;\;\;\;u + v \in T\;\;\;\left[ 2 \right]\]

De [1] y [2] se deduce que \(u + \;v\; \in \;S \cap T\;\;\;\;\)

3. Dejamos a cargo del lector demostrar:

\[u \in S \cap T \Rightarrow \left( {ku} \right) \in S \cap T\]

###### Ejemplo 1

Sean los subespacios de \({\mathbb{R}^3}\):

\[S = \left\{ {\left( {x,y,z} \right)|\;x – 3z = 0} \right\}\]

\[T = \left\{ {\left( {x,y,z} \right)|\;x + y – z = 0} \right\}\]

Hallar \(S \cap T\).

###### Resolución

Por definición \(S \cap T\) es un conjunto que estará formado por los vectores que pertenezcan a \(S\) y a \(T\). Es decir aquellos vectores que satisfagan las ecuaciones de \(S\) y las de \(T\):

\[S \cap T = \left\{ {\left( {x,y,z} \right)|\;x – 3z = 0\;\; \wedge \;\;\;x + y – z = 0} \right\}\]

Se trata de una [recta definida como intersección de dos planos](https://aga.frba.utn.edu.ar/recta-en-r3/#Recta_definida_como_interseccion_de_dos_planos). Una [base](https://aga.frba.utn.edu.ar/conjunto-generador-li-y-ld-base-dimension/#Base_y_dimension_de_un_espacio_vectorial) de la recta es un vector director.

Geométricamente podemos buscar el vector director como el producto vectorial de los vectores normales a los planos:

\[v = {n\_1} \times {n\_2} = \left| {\begin{array}{\*{20}{c}}i&j&k\\1&0&{ – 3}\\1&1&{ – 1}\end{array}} \right| = \left( {3, – 2,1} \right)\]

\[S \cap T = \left\{ {\left( {x,y,z} \right) = \lambda \left( {3, – 2,1} \right)\;\;,\;\;\;\lambda \in \mathbb{R}} \right\}\]

Entonces \(\left\{ {\;\left( {3, – 2,1} \right)\;} \right\}\) es una base de \(S \cap T\).

Otra forma de resolverlo es buscar la solución del sistema de ecuaciones:

\[\;\left\{ {\begin{array}{\*{20}{c}}{x – 3z = 0}\\{x + y – z = 0}\end{array}\; \Rightarrow \;} \right.\left\{ {\begin{array}{\*{20}{c}}{x = 3z}\\{y = z – x = – 2z}\end{array}\; \Rightarrow \;\left( {3z, – 2z,z} \right)\forall z \in \mathbb{R}\;} \right.\]

\[\left( {x,y,z} \right) = z\left( {3, – 2,1} \right)\]

Y entonces otra vez llegamos a que \(\left\{ {\;\left( {3, – 2,1} \right)\;} \right\}\) es una base de \(S \cap T\).

###### Ejemplo 2

Sean los subespacios de \({\mathbb{R}^{2 \times 2}}\):

\[S = \left\{ {A \in {\mathbb{R}^{2 \times 2}}\;|\;\;A = {A^t}} \right\}\]

\[T = gen\;\left\{ {\left( {\begin{array}{\*{20}{c}}1&0\\2&{ – 1}\end{array}} \right),\left( {\begin{array}{\*{20}{c}}1&0\\1&0\end{array}} \right)} \right\}\]

Hallar \(S \cap T\).

###### Resolución

La intersección de subespacios está formada por los vectores que verifican las ecuaciones de dichos subespacios.

¿Qué tiene que cumplir una matriz para pertenecer a \(S\)?

\[S = \left\{ {\left( {\begin{array}{\*{20}{c}}a&b\\c&d\end{array}} \right) \in {\mathbb{R}^{2 \times 2}}\;\;|\;\;\;\;c = b} \right\}\]

¿Qué tiene que cumplir una matriz para pertenecer a \(T\)?

Tiene que poder escribirse como combinación lineal de: \(\left( {\begin{array}{\*{20}{c}}1&0\\2&{ – 1}\end{array}} \right)\;y\left( {\begin{array}{\*{20}{c}}1&0\\1&0\end{array}} \right)\)

Hallemos las ecuaciones del subespacio \(T\):

\[\left( {\begin{array}{\*{20}{c}}a&b\\c&d\end{array}} \right) = \alpha \left( {\begin{array}{\*{20}{c}}1&0\\2&{ – 1}\end{array}} \right) + \beta \left( {\begin{array}{\*{20}{c}}1&0\\1&0\end{array}} \right)\]

\[\left( {\begin{array}{\*{20}{c}}a&b\\c&d\end{array}} \right) = \left( {\begin{array}{\*{20}{c}}{\alpha + \beta }&0\\{2\alpha + \beta }&{ – \alpha }\end{array}} \right)\]

\[\left\{ {\begin{array}{\*{20}{c}}{a = \alpha + \beta }\\{b = 0\;}\\{c = 2\alpha + \beta \;}\\{d = – \alpha \;\;\;}\end{array}} \right.\;\; \Rightarrow \;\;\;\;\left\{ {\begin{array}{\*{20}{c}}{\beta = a + d}\\{b = 0}\\{\beta = c + 2d}\\{\alpha = – d}\end{array}} \right.\;\;\;\; \Rightarrow \;\;\left\{ {\begin{array}{\*{20}{c}}{a + d = c + 2d}\\{b = 0}\end{array}} \right.\]

\[ \Rightarrow \;\;\;T = \left\{ {\left( {\begin{array}{\*{20}{c}}a&b\\c&d\end{array}} \right)|\;\;b = 0\; \wedge \;\;a – c – d = 0} \right\}\]

Ahora planteamos que las matrices de \(S \cap T\;\) deben cumplir con las ecuaciones de \(S\) y las de \(T\):

\[S \cap T = \left\{ {\left( {\begin{array}{\*{20}{c}}a&b\\c&d\end{array}} \right) \in \mathbb{R}\;\;|\;\;\;b = c\; \wedge \;b = 0\; \wedge \;a – c – d = 0} \right\}\]

O sea:

\[b = c = 0\;\; \wedge \;\;a = d\]

Entonces las matrices de \(S \cap T\) son de la forma:

\[\left( {\begin{array}{\*{20}{c}}a&0\\0&a\end{array}} \right) = a\left( {\begin{array}{\*{20}{c}}1&0\\0&1\end{array}} \right)\]

Y una base de \(S \cap T\) es:

\[{B\_{S \cap T}} = \left\{ {\left( {\begin{array}{\*{20}{c}}1&0\\0&1\end{array}} \right)} \right\}\]

Hay un método alternativo más breve para hallar una base de \(S \cap T\) sin necesidad de obtener las ecuaciones de \(T\), como veremos a continuación.

Escribamos una matriz de \(T\) como combinación lineal de los vectores que la generan:

Pero además deben cumplirse las ecuaciones de \(S\) que establecen que \(c = b\). Entonces:

\[2\alpha + \beta = 0 \Rightarrow \;\beta = – 2\alpha \; \Rightarrow \;\left\{ {\begin{array}{\*{20}{c}}{a = – \alpha }\\{b = 0}\\{c = 0}\\{d = – \alpha }\end{array}} \right.\]

Por lo tanto, una matriz de \(S \cap T\) es:

\[\left( {\begin{array}{\*{20}{c}}{ – \alpha }&0\\0&{ – \alpha }\end{array}} \right) = – \alpha \left( {\begin{array}{\*{20}{c}}1&0\\0&1\end{array}} \right)\; \Rightarrow \;\;\;\;{B\_{S \cap T}} = \left\{ {\left( {\begin{array}{\*{20}{c}}1&0\\0&1\end{array}} \right)} \right\}\]

## Suma de subespacios

Dados \(S,\;T\;\) subespacios de \(V\), se define la suma como sigue:

\(S + T = \left\{ {v \in V\;:\;\;v = {v\_1} + {v\_2}\;\;,\;\;\;con\;\;{v\_1} \in S\;,\;\;{v\_2} \in T} \right\}\) suma de subespacios

Propiedad: \(S + T\) es un subespacio del espacio vectorial \(V\).

Dejamos la [demostración](https://es.wikipedia.org/wiki/Demostraci%C3%B3n_en_matem%C3%A1tica) a cargo del lector.

Si conocemos conjuntos generadores de S y de T, podemos hallar generadores de la suma:

\(S = gen\left\{ {{v\_1},{v\_2}, \ldots ,{v\_q}} \right\}\) y \(T = gen\left\{ {{w\_1},{w\_2}, \ldots ,{w\_r}} \right\}\) \(\; \Rightarrow \;S + T = gen\left\{ {{v\_1},{v\_2}, \ldots {v\_q},{w\_1},{w\_2}, \ldots ,{w\_r}} \right\}\)

Para hallar la suma es usual buscar las bases de \(S\) y \(T\). Como las bases son conjuntos generadores LI, si conocemos una base de cada subespacio podremos obtener un conjunto generador de la suma:

Dadas las bases:

\({B\_s} = \left\{ {{v\_1},{v\_2}, \ldots ,{v\_q}} \right\}\) y \({B\_T} = \left\{ {{w\_1},{w\_2}, \ldots ,{w\_r}} \right\}\)

Resulta:

\(\left\{ {{v\_1}, \ldots ,{v\_q},{w\_1}, \ldots ,{w\_r}} \right\}\) conjunto generador de la suma.

Observación: Se obtiene así un conjunto generador de la suma pero **no siempre es linealmente independiente.**

- Si es LI, encontramos una base de la suma.
- Si es LD, podemos extraer una base de la suma eliminando los vectores «que sobran».

###### Ejemplo 1

Dados los siguientes subespacios de \(V = {\mathbb{R}^3}\):

\[S = \left\{ {\left( {x,y,z} \right)|\;x – 3z = 0} \right\}\]

\[T = \left\{ {\left( {x,y,z} \right)|\;x + y – z = 0} \right\}\]

Nos interesa hallar \(S + T\).

Busquemos una base de \(S\). Para eso en la ecuación despejamos una variable:

\[x = 3z\]

Ahora armamos un vector genérico:

\[\left( {x,y,z} \right) = \left( {3z,y,z} \right) = z\left( {3,0,1} \right) + y\left( {0,1,0} \right)\]

\[{B\_S} = \left\{ {\left( {3,0,1} \right),\left( {0,1,0} \right)} \right\}\]

Busquemos una base de \(T\). Para esto en la ecuación despejamos una variable:

\[z = x + y\]

Ahora armamos un vector genérico:

\[\left( {x,y,z} \right) = \left( {x,y,x + y} \right) = x\left( {1,0,1} \right) + y\left( {0,1,1} \right)\]

Entonces

\[{B\_T} = \left\{ {\left( {1,0,1} \right),\left( {0,1,1} \right)} \right\}\]

\[S + T = gen\left\{ {\left( {3,0,1} \right),\left( {0,1,0} \right),\left( {1,0,1} \right),\left( {0,1,1} \right)} \right\}\]

Sabemos que todo conjunto de más de 3 vectores en \({\mathbb{R}^3}\) es linealmente dependiente, ya que la dimensión de \({\mathbb{R}^3}\) es 3. ¿Cómo podemos extraer una base de la suma?

Podríamos armar una matriz con estos 4 vectores y llevarla a la forma escalonada. O si no, como el espacio es \({\mathbb{R}^3}\) podemos pensar geométricamente:

![operaciones con subespacios](https://aga.frba.utn.edu.ar/wp-content/uploads/2016/09/operaciones-con-subespacios.png)
Como \(\left( {1,0,1} \right)\) no verifica la ecuación del plano S, los 3 primeros vectores no son coplanares y por lo tanto forman una base de \(\mathbb{R}^3\). Podemos eliminar \(\left( {0,1,1} \right)\) porque es combinación lineal de dicha base.

Por lo tanto: \(B = \left\{ {\left( {3,0,1} \right),\left( {0,1,0} \right),\left( {1,0,1} \right)} \right\}\) es base de \(S + T\) y es base de \(\mathbb{R}^3\).

En este caso, como \(S + T\;\) es un subespacio de \({R^3}\) de dimensión 3, podemos afirmar que:

\[S + T = {\mathbb{R}^3}\]

Generalizando:

\(S\) subespacio de \(V\)  y   \(\dim \left( S \right) = \dim \left( V \right) \Rightarrow S = V\)

###### Ejemplo 2

Dados los siguientes subespacios de \(V = {\mathbb{R}^4}\):

\[{S\_1} = \left\{ {x \in {\mathbb{R}^4}|\;{x\_1} + {x\_2} = {x\_2} + {x\_4} = 0} \right\}\]

\[{S\_2} = \left\{ {x \in {\mathbb{R}^4}|\;{x\_1} – {x\_4} = {x\_3} + {x\_4} = 0} \right\}\]

Hallar base y dimensión de \({S\_1} + {S\_2}\;\).

###### Resolución

\[\left( {{x\_1},{x\_2},{x\_3},{x\_4}} \right) = \left( { – {x\_2},{x\_2},{x\_3}, – {x\_2}} \right) = {x\_2}\left( { – 1,1,0, – 1} \right) + {x\_3}\left( {0,0,1,0} \right)\]

\[{B\_{{S\_1}}} = \left\{ {\left( {1, – 1,0,1} \right),\left( {0,0,1,0} \right)} \right\}\]

\[\left( {{x\_1},{x\_2},{x\_3},{x\_4}} \right) = \left( {{x\_4},{x\_2}, – {x\_4},{x\_4}} \right) = {x\_4}\left( {1,0, – 1,1} \right) + {x\_2}\left( {0,1,0,0} \right)\]

\[{B\_{{S\_2}}} = \left\{ {\left( {1,0, – 1,1} \right),\left( {0,1,0,0} \right)} \right\}\]

\[{S\_1} + {S\_2} = gen\left\{ {\left( {1, – 1,0,1} \right),\left( {0,0,1,0} \right),\left( {1,0, – 1,1} \right),\left( {0,1,0,0} \right)} \right\}\]

Cómo hemos visto, un método para analizar si son LI o LD, consiste en armar una matriz con los vectores como filas y llevarla a su forma escalonada. Por conveniencia colocaremos los vectores en el siguiente orden:

                                 \(\left( {\begin{array}{\*{20}{c}}1&{ – 1}&0&1\\1&0&{ – 1}&1\\0&1&0&0\\0&0&1&0\end{array}} \right)\)

       \(\mathop  \to \limits\_{{F\_2} \to {F\_2} – {F\_1}} \left( {\begin{array}{\*{20}{c}}1&{ – 1}&0&1\\0&1&{ – 1}&0\\0&1&0&0\\0&0&1&0\end{array}} \right)\)

       \(\mathop  \to \limits\_{{F\_3} \to {F\_3} – {F\_2}} \left( {\begin{array}{\*{20}{c}}1&{ – 1}&0&1\\0&1&{ – 1}&0\\0&0&1&0\\0&0&1&0\end{array}} \right)\)

       \(\mathop  \to \limits\_{{F\_4} \to {F\_4} – {F\_3}} \left( {\begin{array}{\*{20}{c}}1&{ – 1}&0&1\\0&1&{ – 1}&0\\0&0&1&0\\0&0&0&0\end{array}} \right)\)

La matriz escalonada tiene 3 filas LI (su rango es 3), entonces podemos afirmar que la dimensión de \(S + T\) es 3.

Como se anuló la última fila, el vector \(\left( {0,0,1,0} \right)\) es combinación lineal de los otros tres, por lo tanto una base de \(S + T\) es: \({B\_{S + T}} = \left\{ {\left( {1, – 1,0,1} \right),\left( {0,1,0,0} \right),\left( {1,0, – 1,1} \right)} \right\}\).

Recordemos que las filas de la matriz escalonada componen otra base de la suma:

\[B{‘\_{S + T}} = \left\{ {\left( {1, – 1,0,1} \right),\left( {0,1, – 1,0} \right),\left( {0,0,1,0} \right)} \right\}\]

## Suma directa

La suma de dos subespacios es directa si y sólo si la intersección de los subespacios es el vector nulo.

\[S + T\;es\;directa\; \Leftrightarrow \;S \cap T = \left\{ {{0\_V}} \right\}\]

Cuando la suma es directa se escribe:

\[S \oplus T\]

### Ejemplos en \({\rm{V}} = {\mathbb{R}^3}\)

A continuación consideraremos diferentes casos de suma de subespacios en \({\mathbb{R}^3}\).

##### Dos rectas

Un caso posible de suma de dos subespacios en \({\mathbb{R}^3}\) es el de dos rectas que se cortan:

![interseccion de subespacios](https://aga.frba.utn.edu.ar/wp-content/uploads/2016/09/092316_1631_Operaciones1.png "interseccion de subespacios")

Los dos vectores LI de las rectas generan un plano: aquél que contiene a ambas rectas. La suma es directa porque la intersección entre las rectas es el vector nulo.

\[{S\_1} \cap {S\_2} = \left\{ {\left( {0,0,0} \right)} \right\}\;\;\;y\;\;\;{S\_1} + {S\_2} = gen\left\{ {{v\_1},{v\_2}} \right\}\;\]

\({S\_1} \oplus {S\_2} = S\) donde \(S\) es el plano que contiene a las dos rectas

##### Dos planos que se cortan

Otro caso posible de suma de dos subespacios en \({\mathbb{R}^3}\) es el de dos planos que se cortan en una recta:
![suma de subespacios](https://aga.frba.utn.edu.ar/wp-content/uploads/2016/09/092316_1631_Operaciones2.png "suma de subespacios")

\[{S\_1} \cap {S\_2} \ne \left\{ {{0\_V}} \right\}\;\;\;y\;\;\;{S\_1} + {S\_2} = gen{\rm{\{ }}{v\_1},{v\_2},{v\_3},{v\_4}{\rm{]}} = gen\left\{ {\;{v\_1},{v\_2},{v\_3}} \right\}\]

La suma de los subespacios es \({\mathbb{R}^3}\) pero no es suma directa porque la intersección no es el vector nulo:

\[{S\_1} + {S\_2} = {\mathbb{R}^3}\;\]

##### Un plano y una recta incluida en el plano

Otro caso posible de suma de dos subespacios en \({\mathbb{R}^3}\) es el de un plano y una recta incluida en el plano. ![suma directa](https://aga.frba.utn.edu.ar/wp-content/uploads/2016/09/092316_1631_Operaciones3.png "suma directa")

\[{S\_1} + {S\_2} = {S\_1}\;\;\;\;\;\;\;pues\;\;\;{S\_2} \subset {S\_1}\]

Se obtiene el mismo plano, y la suma no es directa porque la intersección no es igual al vector nulo.

##### Un plano y una recta no incluida en el plano

Otro caso posible de suma de dos subespacios en \({\mathbb{R}^3}\) es el de un plano y una recta no incluida en el plano. ![Imagen](https://aga.frba.utn.edu.ar/wp-content/uploads/2016/09/092316_1631_Operaciones4.png)

\[{S\_1} \cap {S\_2} = \left\{ {\left( {0,0,0} \right)} \right\}\;\;\;\;\;y\;\;\;\;\;{S\_1} + {S\_2} = gen\left\{ {{v\_1},{v\_{2,}}{v\_3}} \right\} = {\mathbb{R}^3}\;\;\]

Se genera \({\mathbb{R}^3}\) porque el vector director de la recta no es coplanar con los vectores del plano, y además es directa porque la intersección es el vector nulo:

\[{S\_1} \oplus {S\_2} = {\mathbb{R}^3}\]

Observación: En el último caso, la unión de las bases de los dos subespacios forma una base de todo el espacio. En este caso, cada vector de \({\mathbb{R}^3}\) puede expresarse de forma única como suma de un vector de \({S\_1}\) y otro de \({S\_2}\).

###### Ejercicio para el lector 3

Dados \({S\_1} = gen\left\{ {\left( {1,2,1} \right),\;\left( {0,2,0} \right)} \right\}\) y \({S\_2} = \left\{ {\left( {x,y,z} \right):\;\;\;x + y = y – kz = 0} \right\}\),

a) Hallar los valores de \(k\) para los cuales \({S\_1} \oplus {S\_1} = {\mathbb{R}^3}\).

b) Para \(k = 0\) , comprobar que \(v = \left( {3,2,1} \right)\) puede expresarse de forma única como suma de un vector \({v\_1} \in {S\_1}\) y otro de \({v\_2} \in {S\_2}\).

###### Ejercicio para el lector 4

Sean los subespacios de \({\mathbb{R}^4}\):

\(S = gen\left\{ {\left( {1,1,1,1} \right),\;\left( {0,1,0,1} \right)} \right\}\) y \(T = \left\{ {\left( {x,y,z,t} \right):\;\;\;x – z = 0\;\;\;,\;\;x – z + t = 0} \right\}\)

¿Cuál de las siguientes afirmaciones es correcta? Justificar.

1. \(S \oplus T = {\mathbb{R}^4}\)
2. \(S + T = {\mathbb{R}^4}\)
3. \(S + T = W\;\;\;y\;\dim \left( W \right) = 3\)
4. \(S \oplus T = W\) y \(\dim \left( W \right) = 3\)

## Teorema de la dimensión de la suma

Si \({S\_1}\) y \({S\_2}\) son subespacios de un espacio vectorial \(V\) (de dimensión finita), entonces:

\[\dim \left( {{S\_1} + {S\_2}} \right) = \dim \left( {{S\_1}} \right) + \dim \left( {{S\_2}} \right) – dim\left( {{S\_1} \cap {S\_2}} \right)\]

En el caso particular de que la suma sea directa, como \({S\_1} \cap {S\_2} = \left\{ {{0\_V}} \right\}\) , resulta:

\[\dim \left( {{S\_1} \oplus {S\_2}} \right) = \dim \left( {{S\_1}} \right) + \dim \left( {{S\_2}} \right)\]

###### Ejemplo

Dados los subespacios de \({P\_2}\):

\[{S\_1} = \left\{ {p \in {P\_2}\;|\;\;p\left( 0 \right) = 0} \right\}\]

\[{S\_2} = \left\{ {p \in {P\_2}\;|\;\;p\left( 1 \right) = 0} \right\}\]

Hallar bases de ambos subespacios y de la intersección

###### Resolución

Hallemos una base de \({S\_1}\):

\[p\left( 0 \right) = {a\_0} + {a\_1}0 + {a\_2}{0^2} = 0 \Rightarrow {a\_0} = 0\]

Entonces son los polinomios de la forma:

\[{a\_1}x + {a\_2}{x^2}\]

Luego una base de \({S\_1}\) es:

\[{B\_{{S\_1}}} = \left\{ {x,{x^2}} \right\} \Rightarrow \dim \left( {{S\_1}} \right) = 2\]

Hallemos una base de \({S\_2}\):

\[p\left( 1 \right) = {a\_0} + {a\_1}1 + {a\_2}{1^2} = 0 \Rightarrow {a\_0} + {a\_1} + {a\_2} = 0\]

Entonces son los polinomios de la forma:

\[\left( { – {a\_1} – {a\_2}} \right) + {a\_1}x + {a\_2}{x^2} = {a\_1}\left( { – 1 + x} \right) + {a\_2}\left( { – 1 + {x^2}} \right)\]

\[{B\_{{S\_2}}} = \left\{ { – 1 + x\;\;,\;\;\; – 1 + {x^2}} \right\}\; \Rightarrow \;\dim \left( {{S\_2}} \right) = 2\]

Para buscar \({S\_1} \cap {S\_2}\) debemos plantear que se cumplan las ecuaciones de \({S\_1}\) y también las de \({S\_2}\):

\[{a\_0} = 0\; \wedge \;\;{a\_0} + {a\_1} + {a\_2} = 0 \Rightarrow \;\;{a\_0} = 0\;\; \wedge \;\;{a\_1} = – {a\_2}\]

Los polinomios serán de la forma:

\[{a\_1}x – {a\_1}{x^2} = {a\_1}\left( {{x^2} – x} \right)\]

Luego:

\[{B\_{{S\_1} \cap {S\_2}}} = \left\{ {{x^2} – x} \right\}\; \Rightarrow \;\dim \left( {{S\_1} \cap {S\_2}} \right) = 1\]

Nótese que como conocemos las dimensiones de \({S\_1}\), \({S\_2}\) y \({S\_1} \cap {S\_2}\), podemos calcular la dimensión de \({S\_1} + {S\_2}\):

\[\dim \left( {{S\_1} + {S\_2}} \right) = 2 + 2 – 1 = 3\]

Pero el único subespacio de \({P\_2}\) con dimensión 3 es \({P\_2}\). Luego: \({S\_1} + {S\_2} = {P\_2}\).

###### Ejercicio para el lector 5

Dados los subespacios de \({\mathbb{R}^{2 \times 2}}\):

\[{W\_1}:\left\{ {A \in {\mathbb{R}^{2 \times 2}}\;\;|\;\;A = {A^t}} \right\}\]

\[{W\_2}:\left\{ {A \in {\mathbb{R}^{2 \times 2}}\;|\;\;A = – {A^t}} \right\}\]

a) Hallar bases de \({W\_1}\) y \({W\_2}\)

b) Obtener \({W\_1} \cap {W\_2}\).

c) Sin hallar \({W\_1} + {W\_2}\) analizar la validez de la siguiente afirmación:

\[{W\_1} \oplus {W\_2} = {\mathbb{R}^{2 \times 2}}\]

d) Proponer una base de \({\mathbb{R}^{2 \times 2}}\) formada por matrices simétricas y antisimétricas, y expresar la matriz

\[\left( {\begin{array}{\*{20}{c}}1&2\\3&4\end{array}} \right)\]

como suma de una matriz simétrica más una antisimétrica.

## Producto interno

En la primera unidad vimos producto escalar entre vectores y sus aplicaciones a la Geometría. En esta sección nos proponemos generalizar esta operación a otros espacios vectoriales definiendo la noción general de producto interno a partir de las propiedades del producto escalar.

Definición: Un **producto interno** en un espacio vectorial real \(V\) es una operación que asigna a cada par de vectores \(u\) y \(v\) de \(V\) un número real \(u\;.v\) tal que se verifican las siguientes propiedades (para todo vector \(u,\;v,\;w\) de \(V\) y todo escalar \(\alpha \)):1. \(u \cdot v = v \cdot u\)

2. \(u \cdot \left( {v + w} \right) = \left( {u \cdot v} \right) + \left( {u \cdot w} \right)\)

3. \(\alpha u \cdot v = \alpha \left( {u \cdot v} \right)\)

4.  \(u.u \ge 0\;\;\; \wedge \;\;\;u.u = 0\;\;\;\; \Leftrightarrow \;\;\;\;u = {0\_V}\)

Es posible definir así distintos productos internos en cualquier espacio vectorial (mientras se verifiquen estas propiedades). En nuestra materia, sólo trabajaremos con el producto interno canónico en \({\mathbb{R}^n}\), que es la extensión del producto escalar:

\(\left( {{x\_1},{x\_2}, \ldots ,{x\_n}} \right).\left( {{y\_1},{y\_2}, \ldots ,{y\_n}} \right) = {x\_1}{y\_1} + {x\_2}{y\_2} + \ldots {x\_n}{y\_n}\) producto interno canónico en \(\mathbb{R}^n\)

Esta definición nos permite extender el concepto de ortogonalidad a \({\mathbb{R}^n}\):

\(u \bot v\;\;\; \Leftrightarrow \;\;u.v = 0\) condición de ortogonalidad

###### Ejemplo

Realicemos el producto interno de los vectores de \({\mathbb{R}^4}\):

\[u = \left( {1,2,3,4} \right)\;\;\;\;\;\;\;\;\;v = \left( {1,0,1, – 1} \right)\]

\[u.v = 1.1 + 2.0 + 3.1 + 4.\left( { – 1} \right) = 0\]

Como \(u.v = 0\) entonces \(u\) y \(v\) son ortogonales.\(\;\)

## Complemento ortogonal de un subespacio

Sea \(S\) subespacio de \(V\) (espacio vectorial con producto interno).

El complemento ortogonal de \(S\), que denotamos como \({S^ \bot }\) , es el conjunto de vectores de \(V\) que son ortogonales a cada uno de los vectores de \(S\):

\({S^ \bot } = \left\{ {\;v \in V\;:\;\;v \cdot w = 0\;\;\;\;\forall w \in S\;} \right\}\) complemento ortogonal de \(S\)

Propiedad: \({S^ \bot }\) es un subespacio de \(V\).

1. \({0\_V}\) pertenece a \({S^ \bot }\) pues \({0\_V}.w\; = \;0\) para todo \(w\) de \(S\)

2. Sean \(u,v \in {S^ \bot } \Rightarrow u.w\; = \;0 \wedge v.w\; = \;0\;\;\;\;\forall w \in S \Rightarrow \left( {u + v} \right).w\; = \;u.w\; + \;v.w\; = \;0\)

Por lo tanto \(u + v\) está en \({S^ \bot }\)

3. Si \(u \in {S^ \bot } \Rightarrow ku \in {S^ \bot }\). ¿Por qué?

###### Ejemplo 1

Sea \(S = \left\{ {\left( {x,y,z} \right) \in {\mathbb{R}^3}\;|\;2x + 3y – z = 0} \right\}\). Hallar \({S^ \bot }\).

###### Resolución

Tenemos que buscar los vectores de \({\mathbb{R}^3}\) que sean perpendiculares a todos los vectores de ese plano.

Primero buscamos una base de \(S\), por ejemplo:

\[{B\_S} = \left\{ {\left( { – 1,1,1} \right),\left( {0,1,3} \right)} \right\}\]

Para hallar el complemento ortogonal, buscamos todos los vectores \(\left( {x,y,z} \right)\) que sean ortogonales a \(\left( { – 1,,1,1} \right)\) y a \(\left( {0,1,3} \right)\).

Se obtiene así un sistema de ecuaciones que define el complemento ortogonal:

\[\left\{ {\begin{array}{\*{20}{c}}{\left( {x,y,z} \right).\left( { – 1,1,1} \right) = 0}\\{\left( {x,y,z} \right).\left( {0,1,3} \right) = 0}\end{array}} \right.\; \Rightarrow \;\;\left\{ {\begin{array}{\*{20}{c}}{ – x + y + z = 0\;\;\;\; \Rightarrow \; – x – 3z + z = 0\;}\\{y + 3z = 0\;\;\;}\end{array}} \right.\;\;\]

\[\;\;\left\{ {\begin{array}{\*{20}{c}}{\;x = – 2z}\\{\;y = – 3z}\end{array}} \right.\;\;\;\;\;\;Ecuaciones\;de\;\;{S^ \bot }\;\]

¿Cuál es una base del subespacio \({S^ \bot }\)?

\[{B\_{{S^ \bot }}} = \left\{ {\left( { – 2, – 3,1} \right)} \right\}\]

La base es un vector perpendicular al plano \(S\). Por lo tanto, el complemento ortogonal de un plano que pasa por el origen es la recta perpendicular que pasa por el origen.

![complemento ortogonal de un subespacio](https://aga.frba.utn.edu.ar/wp-content/uploads/2016/09/092316_1631_Operaciones5.png "complemento ortogonal de un subespacio")

Si \(S\) es una recta que pasa por el origen: ¿cuál es su complemento ortogonal?

###### Ejercicio para el lector 6

Para justificar el procedimiento que utilizamos para encontrar las ecuaciones de \({S^ \bot }\), les pedimos que demuestren la siguiente propiedad:

Sean \(u,\;v,\;w\) vectores de \({\mathbb{R}^n}\).

Si \(w\) es ortogonal a \(u\) y a \(v\), entonces es ortogonal a cualquier combinación lineal de \(u\) y \(v\).

###### Ejemplo 2

Dado siguiente subespacio de \({\mathbb{R}^4}\):

\[S = \left\{ {\left( {{x\_1},{x\_2},{x\_3},{x\_4}} \right) \in {\mathbb{R}^4}\;\;|\;\;\;{x\_1} + {x\_2} – 3{x\_3} = 0\; \wedge \;{x\_2} – {x\_4} = 0} \right\}\]

Halle base y dimensión del complemento ortogonal.

###### Resolución

Tenemos que buscar los vectores de \({\mathbb{R}^4}\) que son ortogonales a los vectores de \(S\).

Hallemos una base de \(S\):

\[\left( { – {x\_2} + 3{x\_3}\;\;\;,\;\;\;{x\_2}\;\;,\;\;\;{x\_3}\;\;,\;\;\;{x\_2}} \right) = {x\_2}\left( { – 1,1,0,1} \right) + {x\_3}\left( {3,0,1,0} \right)\]

\[ \Rightarrow {B\_S} = \left\{ {\left( { – 1,1,0,1} \right),\left( {3,0,1,0} \right)} \right\}\]

Ahora buscamos los \(\left( {{x\_1},{x\_2},{x\_3},{x\_4}} \right)\) tales que:

\[\left\{ {\begin{array}{\*{20}{c}}{\left( {{x\_1},{x\_2},{x\_3},{x\_4}} \right)\left( {3,0,1,0} \right) = 0}\\{\left( {{x\_1},{x\_2},{x\_3},{x\_4}} \right)\left( { – 1,1,0,1} \right) = 0}\end{array}} \right.\;\;\;\; \Rightarrow \;\;\;\;\left\{ {\begin{array}{\*{20}{c}}{3{x\_1} + {x\_3} = 0}\\{ – {x\_1} + {x\_2} + {x\_4} = 0}\end{array}} \right.\]

Hallamos las ecuaciones que definen a \({S^ \bot }\):

\[{S^ \bot } = \left\{ {\left( {{x\_1},{x\_2},{x\_3},{x\_4}} \right) \in {\mathbb{R}^4}\;\;|\;\;3{x\_1} + {x\_3} = 0\; \wedge \; – {x\_1} + {x\_2} + {x\_4} = 0\;\;\;} \right\}\]

Busquemos una base de \({S^ \bot }\):

\[\left( {{x\_1}\;\;,\;\;\;{x\_2}\;\;,\;\;\; – 3{x\_1}\;\;,\;\;\;{x\_1} – {x\_2}\;\;} \right) = {x\_1}\left( {1,0, – 3,1} \right) + {x\_2}\left( {0,1,0, – 1} \right)\]

\[ \Rightarrow {B\_{{S^ \bot }}} = \left\{ {\left( {1,0, – 3,1} \right),\left( {0,1,0, – 1} \right)} \right\}\;\; \Rightarrow \;\;\dim \left( {{S^ \bot }} \right) = 2\]

## Propiedades del complemento ortogonal

Sea \(V\) un espacio vectorial de dimensión finita, con producto interno, y sea \(S\) un subespacio de \(V\). Entonces se verifican las siguientes propiedades:

1. \({\left( {{S^ \bot }} \right)^ \bot } = S\)
2. \({V^ \bot } = \left\{ {\;{0\_V}\;} \right\}\) y \(\left\{ {\;{0\_{V\;}}} \right\}{\;^ \bot } = V\)
3. \(S \cap {S^ \bot } = \left\{ {{0\_V}} \right\}\)
4. \(S + {S^ \bot } = V\)

Esta última propiedad significa que cualquier vector de \(V\) puede expresarse como suma de un vector de S más otro de \({S^ \bot }\).

Ilustramos con un ejemplo geométrico de \({\mathbb{R}^3}\):

![Complemento Ortogonal de un Subespacio](https://aga.frba.utn.edu.ar/wp-content/uploads/2016/09/092316_1631_Operaciones6.png "Complemento Ortogonal de un Subespacio")

De las propiedades 3 y 4 se deduce:

\[S \oplus {S^ \bot } = V\]

Y por lo tanto:

\[\dim \left( S \right) + \dim \left( {{S^ \bot }} \right) = \dim \left( V \right)\]

**La unión de una base de \(S\) con una base de \({S^ \bot }\) es base de \(V\).** Esto se aplica para extender una base de \(S\;\)a una base de \(V\), como muestra el siguiente ejemplo.

###### Ejemplo

Sea \(S = \left\{ {\left( {{x\_1},{x\_2},{x\_3},{x\_4}} \right) \in {\mathbb{R}^4}\;:\;\;{x\_1} + {x\_4} = 0\;\;,\;\;{x\_1} – {x\_2} + 3{x\_4} = 0\;} \right\}\).

Hallar una base de \(S\) y extenderla a una base de \({\mathbb{R}^4}\).

###### Resolución

Buscamos una base de S, por ejemplo:

\[{B\_S} = \left\{ {\;\left( {1, – 2,0, – 1} \right),\;\left( {0,0,1,0} \right)} \right\}\]

Como \(dim\left( S \right) = 2\), podemos anticipar que: \(dim({S^ \bot }\) )= 4 – 2 = 2

A partir de la base de S, obtenemos las ecuaciones de \({S^ \bot }\):

\[{S^ \bot }:\left\{ {\begin{array}{\*{20}{c}}{{x\_1} – 2{x\_2} – {x\_4} = 0}\\{{x\_3} = 0}\end{array}} \right.\]

Y hallamos una base de \({S^ \bot }\) , por ejemplo:

\[{B\_{{S^{ \bot \;}}}} = \{ \;\left( {2,1,0,0} \right),\;(\left( {0,1,0, – 2} \right)\} \]

Entonces uniendo las bases de \(S\) y \({S^ \bot }\) resulta:

\(B = \left\{ {\left( {1, – 2,0, – 1} \right),\left( {0,0,1,0} \right),\left( {2,1,0,0} \right),\left( {0,1,0, – 2} \right)} \right\}\) base de \({\mathbb{R}^4}\)

###### Ejercicio para el lector 7

Dados los siguientes subespacios de \({\mathbb{R}^4}\):

\(S = \left\{ {\left( {{x\_1},{x\_2},{x\_3},{x\_4}} \right)\;:\;\;{x\_1} = 0\;\;,\;\;{x\_2} + 2{x\_3} = 0\;} \right\}\) y \(W = gen\left\{ {\;\left( {1,0,0,0} \right),\left( {2,3,k,0} \right)} \right\}\)

Hallar los valores de \(k\) para los cuales \(W = \;{S^ \bot }\).

### Videos relacionados con operaciones entre subespacios
