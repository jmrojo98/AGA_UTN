---
title: Cambio de base
unidad: Transformaciones lineales
tipo: machete
fuente: https://aga.frba.utn.edu.ar/matriz-de-cambio-de-base/
estado: pendiente_revision
ultima_revision: 2026-06-09
---

# Cambio de base

## Formula clave

\[
M(Id)_{BB'}[v]_B=[v]_{B'}
\]

La matriz de cambio de base cambia coordenadas, no cambia el vector.

## Como construir \(M(Id)_{BB'}\)

1. Tomar la base de salida:

\[
B=\{v_1,\ldots,v_n\}
\]

2. Escribir cada \(v_i\) en la base de llegada \(B'\):

\[
[v_i]_{B'}
\]

3. Poner esas coordenadas como columnas:

\[
M(Id)_{BB'}=
\left(
[v_1]_{B'}\ \cdots\ [v_n]_{B'}
\right)
\]

## Inversa

Si:

\[
P=M(Id)_{BB'}
\]

entonces:

\[
P^{-1}=M(Id)_{B'B}
\]

## Si una base es canonica

Si queres pasar de una base \(B\) a la canonica \(E\):

\[
P=M(Id)_{BE}
\]

se arma poniendo los vectores de \(B\) como columnas.

Para pasar de canonica a \(B\):

\[
M(Id)_{EB}=P^{-1}
\]

## Usar una matriz de cambio

Si:

\[
P=M(Id)_{B_1B_2}
\]

entonces:

\[
P[u]_{B_1}=[u]_{B_2}
\]

Para volver:

\[
P^{-1}[u]_{B_2}=[u]_{B_1}
\]

## Cambiar matriz asociada de una TL

Formula general:

\[
M(T)_{B_3B_4}
=
M(Id_W)_{B_2B_4}
M(T)_{B_1B_2}
M(Id_V)_{B_3B_1}
\]

Leer de derecha a izquierda.

## Caso \(T:\mathbb{R}^n \to \mathbb{R}^n\)

Si:

\[
A=M(T)_{EE}
\]

y:

\[
P=M(Id)_{BE}
\]

entonces:

\[
M(T)_{BB}=P^{-1}AP
\]

## Errores que cuestan puntos

- Confundir base de salida con base de llegada.
- Usar \(P\) en vez de \(P^{-1}\).
- Poner coordenadas como filas.
- Pensar que cambia el vector, cuando solo cambian coordenadas.
- En \(P^{-1}AP\), escribir \(PAP^{-1}\) sin justificar.
- Olvidar que en \(P=M(Id)_{BE}\), las columnas son los vectores de \(B\).

## Frases utiles

"Esta matriz no transforma el vector, transforma sus coordenadas de una base a otra."

"Como \(P=M(Id)_{BB'}\), se cumple \(P[v]_B=[v]_{B'}\)."

"Para volver a la base anterior usamos \(P^{-1}\)."

"La matriz de la misma TL en otra base se obtiene componiendo cambios de coordenadas con la matriz asociada original."

## Ver tambien

- [[10_Transformaciones_Lineales/06_Matriz_de_cambio_de_base]]
- [[10_Transformaciones_Lineales/04_Matriz_asociada_a_una_transformacion_lineal]]
- [[10_Transformaciones_Lineales/05_Composicion_e_inversa_de_transformaciones_lineales]]
