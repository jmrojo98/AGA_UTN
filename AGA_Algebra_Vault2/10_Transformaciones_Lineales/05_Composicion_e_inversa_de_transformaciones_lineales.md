---
title: Composicion e inversa de transformaciones lineales
unidad: Transformaciones lineales
seccion: 5
tipo: teoria
fuente: https://aga.frba.utn.edu.ar/composicion-e-inversa-de-transformaciones-lineales/
estado: pendiente_revision
ultima_revision: 2026-06-09
---

# Composicion e inversa de transformaciones lineales

## Idea central

La composicion permite encadenar transformaciones lineales. Si una transformacion lleva de \(U\) a \(V\), y otra lleva de \(V\) a \(W\), entonces se puede aplicar primero la primera y despues la segunda.

La inversa solo existe cuando la transformacion es un isomorfismo: debe ser inyectiva y sobreyectiva.

## Composicion de transformaciones lineales

Sean:

\[
F:U \to V
\]

\[
G:V \to W
\]

Entonces la composicion:

\[
G \circ F:U \to W
\]

se define por:

\[
(G \circ F)(u)=G(F(u))
\]

Primero actua \(F\), despues actua \(G\).

## Propiedad

Si \(F\) y \(G\) son transformaciones lineales, entonces:

\[
G \circ F
\]

tambien es transformacion lineal.

## Orden: dominio y codominio

Para componer, el codominio de la primera debe coincidir con el dominio de la segunda.

Si:

\[
F:\mathbb{R}^2 \to \mathbb{R}^3
\]

\[
G:\mathbb{R}^3 \to \mathbb{R}^2
\]

entonces:

\[
G \circ F:\mathbb{R}^2 \to \mathbb{R}^2
\]

y:

\[
F \circ G:\mathbb{R}^3 \to \mathbb{R}^3
\]

Ambas composiciones existen, pero tienen dominios y codominios distintos.

## Ejemplo de composicion por formula

Sea:

\[
F(x,y)=(x-y,\ x+y,\ 2x)
\]

\[
G(x,y,z)=(x-z,\ y+z)
\]

Entonces:

\[
(G \circ F)(x,y)=G(x-y,\ x+y,\ 2x)
\]

\[
(G \circ F)(x,y)=((x-y)-2x,\ (x+y)+2x)
\]

\[
(G \circ F)(x,y)=(-x-y,\ 3x+y)
\]

En cambio:

\[
(F \circ G)(x,y,z)=F(x-z,\ y+z)
\]

\[
(F \circ G)(x,y,z)=(x-y-2z,\ x+y,\ 2x-2z)
\]

## Matriz asociada a la composicion

Si:

\[
F:U \to V,\quad G:V \to W
\]

y \(B_1,B_2,B_3\) son bases de \(U,V,W\), entonces:

\[
M(G \circ F)_{B_1B_3}
=
M(G)_{B_2B_3}\,M(F)_{B_1B_2}
\]

La matriz de la composicion respeta el mismo orden funcional:

- primero \(F\);
- despues \(G\);
- en matrices queda \(M(G)M(F)\).

## Advertencia sobre el orden

En general:

\[
G \circ F \neq F \circ G
\]

y tambien:

\[
M(G)M(F) \neq M(F)M(G)
\]

Aunque ambas composiciones existan, pueden tener tamanos distintos o representar transformaciones distintas.

## Inversa de una transformacion lineal

Sea:

\[
T:V \to W
\]

Si \(T\) es biyectiva, existe:

\[
T^{-1}:W \to V
\]

tal que:

\[
T^{-1}(w)=v \Leftrightarrow T(v)=w
\]

La inversa deshace lo que hace \(T\).

## Identidades

Si \(T\) es isomorfismo:

\[
T^{-1}\circ T=Id_V
\]

\[
T\circ T^{-1}=Id_W
\]

Ademas, \(T^{-1}\) tambien es transformacion lineal biyectiva.

## Condicion de existencia

Para que exista una transformacion lineal inversa, \(T\) debe ser isomorfismo.

En particular:

- \(Nu(T)=\{0\}\);
- \(Im(T)=W\);
- si \(V\) y \(W\) tienen dimension finita, deben tener la misma dimension.

## Ejemplo de inversa entre \(\mathbb{R}^2\) y \(P_1\)

Sea:

\[
T:\mathbb{R}^2 \to P_1
\]

\[
T(a,b)=a-b+2ax
\]

Para ver si tiene inversa:

### Nucleo

\[
a-b+2ax=0
\]

Comparando coeficientes:

\[
a-b=0,\quad 2a=0
\]

Entonces:

\[
a=0,\quad b=0
\]

\[
Nu(T)=\{(0,0)\}
\]

### Imagen

\[
T(1,0)=1+2x
\]

\[
T(0,1)=-1
\]

Estos dos polinomios son LI, por lo tanto la imagen tiene dimension 2. Como \(P_1\) tambien tiene dimension 2:

\[
Im(T)=P_1
\]

Entonces \(T\) es isomorfismo y existe \(T^{-1}\).

## Como definir la inversa desde una base

Si:

\[
T(1,0)=1+2x
\]

\[
T(0,1)=-1
\]

entonces:

\[
T^{-1}(1+2x)=(1,0)
\]

\[
T^{-1}(-1)=(0,1)
\]

Como \(\{1+2x,-1\}\) es base de \(P_1\), por el [[10_Transformaciones_Lineales/03_Teorema_fundamental_de_transformaciones_lineales|teorema fundamental]] queda definida una unica transformacion lineal inversa.

## Matriz de la transformacion inversa

Si \(T:V \to W\) es isomorfismo y:

\[
M(T)_{BB'} \in \mathbb{R}^{n \times n}
\]

entonces la matriz de \(T^{-1}\) respecto de las bases invertidas es:

\[
M(T^{-1})_{B'B}
=
\left(M(T)_{BB'}\right)^{-1}
\]

Es decir:

- \(M(T)_{BB'}\) va de coordenadas en \(B\) a coordenadas en \(B'\);
- \(M(T^{-1})_{B'B}\) vuelve de coordenadas en \(B'\) a coordenadas en \(B\).

## Caso canonico en \(\mathbb{R}^n\)

Si:

\[
T:\mathbb{R}^n \to \mathbb{R}^n
\]

y:

\[
A=M(T)_{EE}
\]

entonces:

\[
A^{-1}=M(T^{-1})_{EE}
\]

## Ejemplo: hallar formula de la inversa con matriz

Sea:

\[
T(x,y,z)=(x+y,\ x-z,\ z)
\]

La matriz estandar es:

\[
A=
\begin{pmatrix}
1 & 1 & 0\\
1 & 0 & -1\\
0 & 0 & 1
\end{pmatrix}
\]

Si:

\[
A^{-1}=
\begin{pmatrix}
0 & 1 & 1\\
1 & -1 & -1\\
0 & 0 & 1
\end{pmatrix}
\]

entonces:

\[
T^{-1}(x,y,z)=(y+z,\ x-y-z,\ z)
\]

## Ejercicios con parametro

Cuando piden valores de un parametro para que una composicion sea biyectiva:

1. Componer las transformaciones o multiplicar matrices asociadas.
2. Obtener la matriz de la composicion.
3. Como debe ser isomorfismo entre espacios de igual dimension, pedir determinante no nulo.
4. Resolver la condicion sobre el parametro.

Para calcular \((F\circ G)^{-1}(w)\), se puede:

- hallar la matriz de \(F\circ G\);
- invertirla;
- multiplicar por \(w\);
- o resolver \((F\circ G)(v)=w\).

## Errores tipicos

- Escribir \(F \circ G\) cuando se esta aplicando primero \(F\) y despues \(G\).
- Multiplicar matrices en el orden equivocado.
- Olvidar revisar si la composicion existe por dominios y codominios.
- Suponer que toda TL tiene inversa.
- Usar inversa de matriz cuando la matriz no es cuadrada o no es inversible.
- No invertir las bases en la matriz de la inversa: \(M(T^{-1})_{B'B}\).

## Checklist de estudio

- Puedo componer TL por formula.
- Puedo identificar dominio y codominio de una composicion.
- Puedo construir la matriz de una composicion como producto de matrices.
- Puedo decidir si una TL tiene inversa.
- Puedo hallar la matriz de la inversa usando la inversa de la matriz asociada.
- Puedo resolver ejercicios con parametro usando determinante no nulo.

## Conexiones

- Usa [[10_Transformaciones_Lineales/04_Matriz_asociada_a_una_transformacion_lineal|matriz asociada]] para pasar composicion a producto de matrices.
- Usa [[10_Transformaciones_Lineales/02_Nucleo_imagen_y_clasificacion|isomorfismo]] para decidir existencia de inversa.
- Usa [[10_Transformaciones_Lineales/03_Teorema_fundamental_de_transformaciones_lineales|teorema fundamental]] para definir inversas a partir de imagenes de una base.

## Fuente

- AGA FRBA: https://aga.frba.utn.edu.ar/composicion-e-inversa-de-transformaciones-lineales/
