---
title: Matriz de cambio de base
unidad: Transformaciones lineales
seccion: 6
tipo: teoria
fuente: https://aga.frba.utn.edu.ar/matriz-de-cambio-de-base/
estado: pendiente_revision
ultima_revision: 2026-06-09
---

# Matriz de cambio de base

## Idea central

La matriz de cambio de base no cambia el vector. Cambia las coordenadas con las que describimos ese mismo vector.

Se construye como matriz asociada a la transformacion identidad:

\[
Id:V \to V,\quad Id(v)=v
\]

Como el vector no cambia, lo unico que cambia es la base usada para escribir sus coordenadas.

## Definicion

Sean:

\[
B=\{v_1,\ldots,v_n\}
\]

\[
B'=\{w_1,\ldots,w_n\}
\]

dos bases de un mismo espacio vectorial \(V\).

La matriz de cambio de base de \(B\) a \(B'\) es:

\[
M(Id)_{BB'}
\]

y se construye como:

\[
M(Id)_{BB'}
=
\left(
[v_1]_{B'}
\ [v_2]_{B'}
\ \cdots
\ [v_n]_{B'}
\right)
\]

Cada columna es un vector de la base vieja \(B\), escrito en coordenadas de la base nueva \(B'\).

## Propiedad fundamental

\[
M(Id)_{BB'}[v]_B=[v]_{B'}
\]

Lectura:

- entra el vector escrito en coordenadas de \(B\);
- sale el mismo vector escrito en coordenadas de \(B'\).

El vector no se transforma. Solo cambia la descripcion por coordenadas.

## Matriz inversa

Si:

\[
P=M(Id)_{BB'}
\]

entonces:

\[
P^{-1}=M(Id)_{B'B}
\]

La inversa vuelve de la base \(B'\) a la base \(B\).

## Rango e inversibilidad

La matriz de cambio de base siempre es cuadrada e inversible.

Razon:

- sus columnas son coordenadas de vectores de una base;
- esos vectores son LI;
- por lo tanto la matriz tiene rango \(n\).

## Caso con base canonica

Si \(E\) es la base canonica, entonces:

\[
M(Id)_{BE}
\]

se obtiene colocando directamente los vectores de \(B\) como columnas.

Ejemplo:

\[
B=\{(1,0),(1,3)\}
\]

Entonces:

\[
M(Id)_{BE}
=
\begin{pmatrix}
1 & 1\\
0 & 3
\end{pmatrix}
\]

Para volver:

\[
M(Id)_{EB}=
\left(M(Id)_{BE}\right)^{-1}
\]

## Como usar una matriz de cambio de base

Si:

\[
P=M(Id)_{B_1B_2}
\]

entonces:

\[
P[u]_{B_1}=[u]_{B_2}
\]

Para ir al reves:

\[
P^{-1}[u]_{B_2}=[u]_{B_1}
\]

Importante: si solo se conocen las coordenadas y la matriz de cambio, no siempre se puede conocer el vector usual. Para eso hace falta saber alguna de las bases.

## Hallar una base desconocida desde una matriz de cambio

Si se conoce:

- una base \(B_1=\{v_1,\ldots,v_n\}\);
- la matriz \(P=M(Id)_{B_1B_2}\);

entonces se puede reconstruir \(B_2\).

La idea es usar que cada columna de \(P\) dice como se escribe cada \(v_i\) en la base \(B_2\).

Ejemplo conceptual:

Si:

\[
P=
\begin{pmatrix}
1 & 1\\
0 & -3
\end{pmatrix}
\]

entonces:

\[
v_1=1w_1+0w_2
\]

\[
v_2=1w_1-3w_2
\]

Con esas ecuaciones se despejan \(w_1,w_2\).

## Como afecta el cambio de base a una matriz asociada

Sean:

\[
T:V \to W
\]

con bases:

- \(B_1,B_3\) en \(V\);
- \(B_2,B_4\) en \(W\).

La relacion entre dos matrices asociadas de la misma TL es:

\[
M(T)_{B_3B_4}
=
M(Id_W)_{B_2B_4}\,
M(T)_{B_1B_2}\,
M(Id_V)_{B_3B_1}
\]

Lectura de derecha a izquierda:

1. Pasar coordenadas del dominio desde \(B_3\) a \(B_1\).
2. Aplicar la matriz vieja de \(T\), que va de \(B_1\) a \(B_2\).
3. Pasar coordenadas del codominio desde \(B_2\) a \(B_4\).

## Caso particular: \(T:\mathbb{R}^n \to \mathbb{R}^n\)

Si:

\[
A=M(T)_{EE}
\]

es la matriz estandar, y \(B\) es una base de \(\mathbb{R}^n\), entonces:

\[
M(T)_{BB}=P^{-1}AP
\]

donde:

\[
P=M(Id)_{BE}
\]

Es decir, \(P\) tiene como columnas los vectores de la base \(B\) escritos en la base canonica.

## Interpretacion

La formula:

\[
M(T)_{BB}=P^{-1}AP
\]

significa:

1. \(P\) pasa coordenadas de \(B\) a canonicas.
2. \(A\) aplica la transformacion en coordenadas canonicas.
3. \(P^{-1}\) vuelve de canonicas a coordenadas de \(B\).

## Relacion con matrices semejantes

Las matrices:

\[
A
\]

y:

\[
P^{-1}AP
\]

representan la misma transformacion lineal en bases distintas. Por eso se llaman matrices semejantes.

Este tema prepara la unidad de autovalores, autovectores y diagonalizacion.

## Ejemplo: diagonalizar por una base conveniente

Si:

\[
A=
\begin{pmatrix}
1 & 3\\
2 & 2
\end{pmatrix}
\]

y:

\[
B=\{(1,1),(3,-2)\}
\]

entonces:

\[
P=M(Id)_{BE}
=
\begin{pmatrix}
1 & 3\\
1 & -2
\end{pmatrix}
\]

y:

\[
M(T)_{BB}=P^{-1}AP
\]

En la fuente, el resultado queda diagonal:

\[
M(T)_{BB}
=
\begin{pmatrix}
4 & 0\\
0 & -1
\end{pmatrix}
\]

La interpretacion es que, en esa base, la transformacion actua de manera mas simple.

## Errores tipicos

- Creer que la matriz de cambio de base transforma el vector; transforma coordenadas.
- Confundir \(M(Id)_{BB'}\) con \(M(Id)_{B'B}\).
- Usar \(P\) cuando habia que usar \(P^{-1}\).
- Poner como columnas las coordenadas en la base equivocada.
- En \(P^{-1}AP\), invertir el orden de los factores.
- Olvidar que \(P=M(Id)_{BE}\) tiene como columnas los vectores de \(B\) en coordenadas canonicas.
- Intentar cambiar de base entre bases de espacios distintos.

## Checklist de estudio

- Puedo construir \(M(Id)_{BB'}\).
- Puedo usar \(P[v]_B=[v]_{B'}\).
- Puedo volver con \(P^{-1}\).
- Puedo reconocer cuando una matriz de cambio de base se obtiene poniendo vectores como columnas.
- Puedo cambiar la matriz asociada de una TL entre bases distintas.
- Puedo usar \(M(T)_{BB}=P^{-1}AP\) en el caso \(\mathbb{R}^n \to \mathbb{R}^n\).

## Conexiones

- Depende de [[10_Transformaciones_Lineales/04_Matriz_asociada_a_una_transformacion_lineal|matriz asociada]].
- Usa [[10_Transformaciones_Lineales/05_Composicion_e_inversa_de_transformaciones_lineales|composicion e inversa]] para justificar productos e inversas.
- Prepara matrices semejantes, autovalores, autovectores y diagonalizacion.

## Fuente

- AGA FRBA: https://aga.frba.utn.edu.ar/matriz-de-cambio-de-base/
