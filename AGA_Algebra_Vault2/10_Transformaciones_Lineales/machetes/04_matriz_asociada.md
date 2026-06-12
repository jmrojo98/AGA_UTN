---
title: Matriz asociada
unidad: Transformaciones lineales
tipo: machete
fuente: https://aga.frba.utn.edu.ar/matriz-asociada-a-una-transformacion-lineal/
estado: pendiente_revision
ultima_revision: 2026-06-09
---

# Matriz asociada

## Formula clave

\[
M(T)_{BB'}[v]_B=[T(v)]_{B'}
\]

La matriz asociada toma coordenadas en la base del dominio y devuelve coordenadas en la base del codominio.

## Como construir \(M(T)_{BB'}\)

1. Tomar la base del dominio:

\[
B=\{v_1,\ldots,v_n\}
\]

2. Aplicar \(T\) a cada vector:

\[
T(v_1),\ldots,T(v_n)
\]

3. Escribir cada transformado en coordenadas de \(B'\):

\[
[T(v_i)]_{B'}
\]

4. Poner esas coordenadas como columnas:

\[
M(T)_{BB'}=
\left(
[T(v_1)]_{B'}
\cdots
[T(v_n)]_{B'}
\right)
\]

## Orden de la matriz

Si:

\[
T:V \to W,\quad dim(V)=n,\quad dim(W)=m
\]

entonces:

\[
M(T)_{BB'} \in \mathbb{R}^{m \times n}
\]

Columnas = dominio. Filas = codominio.

## Matriz estandar

Es la matriz asociada usando bases canonicas.

Para \(T:\mathbb{R}^n \to \mathbb{R}^m\):

\[
[T]=
\left(
T(e_1)\ T(e_2)\ \cdots\ T(e_n)
\right)
\]

## Para calcular \(T(v)\)

1. Hallar \([v]_B\).
2. Multiplicar \(M(T)_{BB'}[v]_B\).
3. Eso da \([T(v)]_{B'}\).
4. Reconstruir \(T(v)\) usando \(B'\).

## Para hallar formula

1. Tomar vector generico.
2. Escribirlo en coordenadas de \(B\).
3. Multiplicar por la matriz.
4. Interpretar el resultado en \(B'\).
5. Simplificar.

## Para hallar nucleo

Resolver:

\[
M(T)_{BB'}[v]_B=0
\]

Despues convertir las coordenadas obtenidas a vectores del dominio si \(B\) no es canonica.

## Para hallar imagen

Las columnas generan la imagen en coordenadas de \(B'\).

Depurar columnas LD y convertir a vectores del codominio si hace falta.

## Errores que cuestan puntos

- Multiplicar la matriz por \(v\) en vez de por \([v]_B\).
- Creer que el resultado ya es \(T(v)\), cuando en realidad es \([T(v)]_{B'}\).
- Poner transformados como filas.
- No convertir coordenadas cuando las bases no son canonicas.
- Confundir cantidad de filas y columnas.

## Frase de parcial

"La matriz asociada trabaja con coordenadas: multiplicamos por las coordenadas del vector en la base del dominio y obtenemos las coordenadas del transformado en la base del codominio."

## Ver tambien

- [[10_Transformaciones_Lineales/04_Matriz_asociada_a_una_transformacion_lineal]]
- [[10_Transformaciones_Lineales/03_Teorema_fundamental_de_transformaciones_lineales]]
- [[10_Transformaciones_Lineales/02_Nucleo_imagen_y_clasificacion]]
