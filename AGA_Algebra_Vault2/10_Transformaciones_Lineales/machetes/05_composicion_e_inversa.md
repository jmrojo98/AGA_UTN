---
title: Composicion e inversa
unidad: Transformaciones lineales
tipo: machete
fuente: https://aga.frba.utn.edu.ar/composicion-e-inversa-de-transformaciones-lineales/
estado: pendiente_revision
ultima_revision: 2026-06-09
---

# Composicion e inversa

## Composicion

Si:

\[
F:U \to V
\]

\[
G:V \to W
\]

entonces:

\[
G \circ F:U \to W
\]

\[
(G \circ F)(u)=G(F(u))
\]

Primero se aplica \(F\), despues \(G\).

## Como componer por formula

1. Verificar que el codominio de la primera coincida con el dominio de la segunda.
2. Aplicar la funcion interna.
3. Reemplazar ese resultado en la funcion externa.
4. Simplificar.
5. Escribir dominio y codominio.

## Matriz de una composicion

\[
M(G \circ F)_{B_1B_3}
=
M(G)_{B_2B_3}\,M(F)_{B_1B_2}
\]

Orden importante:

- \(G \circ F\): primero \(F\), despues \(G\);
- producto: \(M(G)M(F)\).

## Inversa

Una TL \(T:V \to W\) tiene inversa si y solo si es isomorfismo.

Criterios:

- \(Nu(T)=\{0\}\);
- \(Im(T)=W\);
- si hay matriz cuadrada asociada, determinante no nulo.

La inversa cumple:

\[
T^{-1}\circ T=Id_V
\]

\[
T\circ T^{-1}=Id_W
\]

## Matriz de la inversa

Si \(T\) es isomorfismo:

\[
M(T^{-1})_{B'B}
=
\left(M(T)_{BB'}\right)^{-1}
\]

Atencion: las bases se invierten.

## Para hallar formula de \(T^{-1}\)

### Metodo A: con matriz

1. Hallar \(A=M(T)\).
2. Calcular \(A^{-1}\).
3. Usar \(A^{-1}\) como matriz de \(T^{-1}\).
4. Leer la formula desde las columnas o multiplicar por el vector generico.

### Metodo B: resolviendo ecuaciones

1. Escribir \(T(v)=w\).
2. Resolver \(v\) en funcion de \(w\).
3. Esa expresion es \(T^{-1}(w)\).

## Ejercicio con parametro

Para que una composicion sea biyectiva:

1. Hallar matriz de la composicion.
2. Pedir:

\[
\det(M)\neq 0
\]

3. Resolver valores prohibidos del parametro.

## Errores que cuestan puntos

- Cambiar el orden de composicion.
- Multiplicar matrices en el orden incorrecto.
- Componer funciones cuyos espacios no encajan.
- Decir que hay inversa sin probar isomorfismo.
- Olvidar que la inversa va de \(W\) a \(V\).
- No cambiar el orden de bases en \(M(T^{-1})_{B'B}\).

## Frases utiles

"La composicion \(G \circ F\) aplica primero \(F\) y luego \(G\)."

"Matricialmente, la composicion se representa con el producto \(M(G)M(F)\)."

"La inversa existe porque la transformacion es un isomorfismo."

"La matriz asociada a la inversa es la inversa de la matriz asociada, pero con las bases intercambiadas."

## Ver tambien

- [[10_Transformaciones_Lineales/05_Composicion_e_inversa_de_transformaciones_lineales]]
- [[10_Transformaciones_Lineales/04_Matriz_asociada_a_una_transformacion_lineal]]
- [[10_Transformaciones_Lineales/02_Nucleo_imagen_y_clasificacion]]
