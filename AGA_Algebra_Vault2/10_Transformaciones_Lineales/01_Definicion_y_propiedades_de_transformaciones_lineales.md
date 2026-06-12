---
title: Definicion y propiedades de las transformaciones lineales
unidad: Transformaciones lineales
seccion: 1
tipo: teoria
fuente: https://aga.frba.utn.edu.ar/definicion-y-propiedades-de-las-transformaciones-lineales/
estado: pendiente_revision
ultima_revision: 2026-06-06
---

# Definicion y propiedades de las transformaciones lineales

## Idea central

Una transformacion lineal es una funcion entre espacios vectoriales que respeta la estructura lineal: suma de vectores y producto por escalares.

No alcanza con que una funcion reciba vectores y devuelva vectores. Para ser transformacion lineal debe conservar las operaciones basicas del espacio vectorial.

## Definicion

Sean \(V\) y \(W\) espacios vectoriales. Una funcion

\[
F: V \to W
\]

es una transformacion lineal si para todo \(u, v \in V\) y para todo \(k \in \mathbb{R}\) cumple:

\[
F(u+v)=F(u)+F(v)
\]

\[
F(kv)=kF(v)
\]

Estas dos condiciones tambien pueden leerse como:

- respeta sumas;
- respeta escalares;
- por lo tanto respeta combinaciones lineales.

## Propiedades inmediatas

Si \(T\) es transformacion lineal, entonces:

### 1. El cero va al cero

\[
T(0_V)=0_W
\]

Esto es condicion necesaria. Si una funcion no manda el vector nulo del dominio al vector nulo del codominio, no puede ser transformacion lineal.

Importante: que el cero vaya al cero no alcanza para probar que sea TL. Solo sirve para descartar rapido.

### 2. La imagen del opuesto es el opuesto de la imagen

\[
T(-v)=-T(v)
\]

Esto sale de aplicar la condicion de homogeneidad con el escalar \(-1\).

### 3. Conserva combinaciones lineales

Si \(v_1,\ldots,v_r \in V\) y \(\alpha_1,\ldots,\alpha_r \in \mathbb{R}\), entonces:

\[
F(\alpha_1v_1+\cdots+\alpha_rv_r)
=
\alpha_1F(v_1)+\cdots+\alpha_rF(v_r)
\]

Esta es la propiedad mas importante para lo que viene despues: permite definir una TL conociendo que hace sobre una base y conecta con [[10_Transformaciones_Lineales/00_Unidad_Transformaciones_Lineales|matriz asociada, nucleo e imagen]].

## Como probar que una funcion es TL

Procedimiento general:

1. Identificar dominio y codominio.
2. Verificar si \(F(0_V)=0_W\). Si falla, no es TL.
3. Tomar vectores genericos \(u, v \in V\) y probar \(F(u+v)=F(u)+F(v)\).
4. Tomar un escalar generico \(k\) y probar \(F(kv)=kF(v)\).
5. Si ambas condiciones se cumplen, la funcion es TL.

Ver tambien: [[10_Transformaciones_Lineales/machetes/01_como_decidir_si_es_transformacion_lineal|Machete - Como decidir si es transformacion lineal]].

## Ejemplos sinteticos de la fuente

### Ejemplo A: funcion de \(\mathbb{R}^3\) a \(\mathbb{R}^2\)

Una funcion del tipo

\[
T(x,y,z)=(x+z,\ y-2z)
\]

es candidata a TL porque manda \((0,0,0)\) a \((0,0)\). Luego se prueba con vectores genericos que respeta suma y producto por escalar.

Idea de estudio: cuando todas las componentes son combinaciones lineales de las variables, sin constantes ni potencias, suele ser TL.

### Ejemplo B: evaluacion de polinomios en cero

La funcion

\[
F:P_2 \to \mathbb{R}, \quad F(p)=p(0)
\]

es TL. Evaluar una suma en cero equivale a sumar las evaluaciones, y evaluar \(k p\) equivale a multiplicar por \(k\) la evaluacion.

Idea de estudio: no todas las TL viven entre \(\mathbb{R}^n\). Tambien puede haber TL entre espacios de polinomios, matrices u otros espacios vectoriales.

### Ejemplo C: producto vectorial con un vector fijo

Si \(w_0\) es fijo, la funcion

\[
T(v)=v \times w_0
\]

es TL de \(\mathbb{R}^3\) en \(\mathbb{R}^3\). La razon es que el producto vectorial distribuye respecto de la suma y permite sacar escalares.

Idea de estudio: si el vector fijo no cambiara, la transformacion es lineal respecto del vector variable.

## Como descartar que no es TL

Hay dos descartes rapidos:

### 1. Aparece una constante independiente

Ejemplo:

\[
T(x,y)=(2x-1,\ y)
\]

No es TL porque \(T(0,0)=(-1,0)\), no el vector nulo.

### 2. Aparecen potencias u operaciones no lineales

Ejemplo:

\[
T(a,b)=(a^2,\ b)
\]

No es TL porque no respeta el producto por escalar en general:

\[
T(k(a,b)) \neq kT(a,b)
\]

## Errores tipicos

- Creer que basta con que \(F(0)=0\). Es necesario, pero no suficiente.
- Probar solo con un ejemplo numerico. Para demostrar que es TL hay que usar vectores y escalares genericos.
- Olvidar revisar dominio y codominio.
- Confundir funcion lineal de una variable con transformacion lineal entre espacios vectoriales.
- Ver una formula "parecida a lineal" y no detectar terminos constantes o cuadrados.

## Checklist de estudio

- Puedo explicar que una TL es una funcion entre espacios vectoriales.
- Puedo escribir las dos condiciones de linealidad.
- Puedo usar \(T(0)=0\) para descartar rapido.
- Puedo demostrar linealidad con vectores genericos.
- Puedo reconocer que una TL conserva combinaciones lineales.
- Puedo detectar ejemplos no lineales por constantes o potencias.

## Conexiones

- La conservacion de combinaciones lineales se usara en el [[10_Transformaciones_Lineales/00_Unidad_Transformaciones_Lineales|teorema fundamental de las transformaciones lineales]].
- El hecho de que una TL mande el cero al cero conecta con el futuro concepto de nucleo.
- La descripcion de imagenes de combinaciones lineales conecta con imagen, generadores y matriz asociada.

## Fuente

- AGA FRBA: https://aga.frba.utn.edu.ar/definicion-y-propiedades-de-las-transformaciones-lineales/
