---
title: Matriz asociada a una transformacion lineal
unidad: Transformaciones lineales
seccion: 4
tipo: teoria
fuente: https://aga.frba.utn.edu.ar/matriz-asociada-a-una-transformacion-lineal/
estado: pendiente_revision
ultima_revision: 2026-06-09
---

# Matriz asociada a una transformacion lineal

## Idea central

Una transformacion lineal entre espacios de dimension finita puede representarse mediante una matriz, pero esa matriz depende de las bases elegidas en el dominio y en el codominio.

La matriz asociada no opera directamente con los vectores abstractos: opera con sus coordenadas en una base.

## Caso estandar

Si:

\[
T:\mathbb{R}^n \to \mathbb{R}^m
\]

y se usan las bases canonicas, la matriz asociada se llama **matriz estandar**.

Para construirla:

1. Aplicar \(T\) a cada vector de la base canonica del dominio.
2. Colocar esos transformados como columnas.

Ejemplo:

\[
T(x,y)=(x+2y,\ x-y,\ y)
\]

Entonces:

\[
T(1,0)=(1,1,0)
\]

\[
T(0,1)=(2,-1,1)
\]

Por lo tanto:

\[
[T]=
\begin{pmatrix}
1 & 2\\
1 & -1\\
0 & 1
\end{pmatrix}
\]

La transformacion va de \(\mathbb{R}^2\) a \(\mathbb{R}^3\), entonces la matriz tiene orden \(3 \times 2\).

## Matriz asociada en bases cualesquiera

Sea:

\[
T:V \to W
\]

con:

\[
dim(V)=n,\quad dim(W)=m
\]

Sea:

\[
B=\{v_1,\ldots,v_n\}
\]

base de \(V\), y:

\[
B'=\{w_1,\ldots,w_m\}
\]

base de \(W\).

La matriz asociada de \(T\) respecto de \(B\) y \(B'\) se denota:

\[
M(T)_{BB'}
\]

Se construye por columnas:

\[
M(T)_{BB'}=
\left(
[T(v_1)]_{B'}
[T(v_2)]_{B'}
\cdots
[T(v_n)]_{B'}
\right)
\]

Cada columna es el transformado de un vector de la base del dominio, expresado en coordenadas de la base del codominio.

## Orden de la matriz

Si:

\[
dim(V)=n,\quad dim(W)=m
\]

entonces:

\[
M(T)_{BB'} \in \mathbb{R}^{m \times n}
\]

Regla rapida:

- columnas = dimension del dominio;
- filas = dimension del codominio.

## Propiedad fundamental

La matriz asociada cumple:

\[
M(T)_{BB'}[v]_B=[T(v)]_{B'}
\]

Lectura:

- entra el vector \(v\) escrito en coordenadas de la base \(B\);
- sale el transformado \(T(v)\) escrito en coordenadas de la base \(B'\).

No sale necesariamente el vector final en su forma usual. Si \(B'\) no es canonica, hay que convertir esas coordenadas al vector del codominio.

## Como usar una matriz asociada para calcular \(T(v)\)

1. Escribir \(v\) en coordenadas de la base del dominio:

\[
[v]_B
\]

2. Multiplicar:

\[
M(T)_{BB'}[v]_B
\]

3. El resultado es:

\[
[T(v)]_{B'}
\]

4. Convertir esas coordenadas usando la base \(B'\).

## Como hallar la formula de \(T\) desde una matriz asociada

1. Tomar un vector generico del dominio.
2. Hallar sus coordenadas en \(B\).
3. Multiplicar por \(M(T)_{BB'}\).
4. Interpretar el resultado como coordenadas en \(B'\).
5. Reconstruir el objeto del codominio.

Esto es especialmente importante cuando el codominio no es \(\mathbb{R}^m\), por ejemplo cuando es un espacio de polinomios.

## Ejemplo con polinomios

Si:

\[
F:\mathbb{R}^2 \to P_1
\]

y se conoce:

\[
M(F)_{BB'}=
\begin{pmatrix}
1 & 2\\
1 & 2
\end{pmatrix}
\]

con:

\[
B=\{(1,0),(1,1)\}
\]

\[
B'=\{1,1-x\}
\]

Para hallar \(F(2,1)\):

1. Escribir \((2,1)\) en la base \(B\):

\[
(2,1)=1(1,0)+1(1,1)
\]

\[
[(2,1)]_B=
\begin{pmatrix}
1\\
1
\end{pmatrix}
\]

2. Multiplicar:

\[
\begin{pmatrix}
1 & 2\\
1 & 2
\end{pmatrix}
\begin{pmatrix}
1\\
1
\end{pmatrix}
=
\begin{pmatrix}
3\\
3
\end{pmatrix}
\]

3. Interpretar en \(B'\):

\[
F(2,1)=3\cdot 1+3(1-x)=6-3x
\]

## Hallar nucleo usando matriz asociada

Para hallar \(Nu(T)\) desde la matriz:

\[
M(T)_{BB'}[v]_B=0
\]

Se resuelve el sistema homogeneo en coordenadas. Las soluciones obtenidas son coordenadas en \(B\), no necesariamente vectores usuales. Si hace falta, se reconstruyen los vectores del dominio usando la base \(B\).

## Hallar imagen usando matriz asociada

Las columnas de la matriz asociada generan la imagen en coordenadas respecto de \(B'\).

Para obtener una base de la imagen:

1. Tomar las columnas de \(M(T)_{BB'}\).
2. Depurarlas hasta dejar columnas LI.
3. Interpretar esas coordenadas en la base \(B'\).

Si la base del codominio es canonica, las columnas ya son vectores usuales del codominio.

## Errores tipicos

- Multiplicar la matriz asociada por el vector usual cuando deberia multiplicarse por \([v]_B\).
- Olvidar que el resultado de la multiplicacion son coordenadas en \(B'\).
- Confundir matriz estandar con matriz asociada en bases no canonicas.
- Poner como filas lo que debe ir como columnas.
- Equivocar el orden: una TL de \(\mathbb{R}^n\) a \(\mathbb{R}^m\) tiene matriz \(m \times n\).
- Hallar nucleo en coordenadas y no convertir a vectores del dominio cuando el ejercicio lo pide.

## Checklist de estudio

- Puedo construir una matriz estandar aplicando \(T\) a la base canonica.
- Puedo construir \(M(T)_{BB'}\) con bases no canonicas.
- Puedo usar \(M(T)_{BB'}[v]_B=[T(v)]_{B'}\).
- Puedo calcular \(T(v)\) desde una matriz asociada.
- Puedo hallar formula, nucleo e imagen desde una matriz asociada.

## Conexiones

- Depende de [[10_Transformaciones_Lineales/03_Teorema_fundamental_de_transformaciones_lineales|teorema fundamental]], porque las columnas son imagenes de una base.
- Se conecta con [[10_Transformaciones_Lineales/02_Nucleo_imagen_y_clasificacion|nucleo e imagen]] mediante sistemas y columnas de la matriz.
- Prepara [[10_Transformaciones_Lineales/05_Composicion_e_inversa_de_transformaciones_lineales|composicion e inversa]], donde aparecen productos e inversas de matrices asociadas.

## Fuente

- AGA FRBA: https://aga.frba.utn.edu.ar/matriz-asociada-a-una-transformacion-lineal/
