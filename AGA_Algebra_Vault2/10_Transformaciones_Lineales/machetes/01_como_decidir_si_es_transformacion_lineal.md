---
title: Como decidir si es transformacion lineal
unidad: Transformaciones lineales
tipo: machete
fuente: https://aga.frba.utn.edu.ar/definicion-y-propiedades-de-las-transformaciones-lineales/
estado: pendiente_revision
ultima_revision: 2026-06-06
---

# Como decidir si es transformacion lineal

## Cuando usarlo

Cuando el ejercicio pide:

- decidir si una funcion es transformacion lineal;
- justificar si una aplicacion es TL;
- encontrar por que una funcion no es TL.

## Datos que necesito

- Dominio \(V\).
- Codominio \(W\).
- Formula o regla de asignacion de \(T\).

## Procedimiento

### Paso 1: probar el cero

Calcular:

\[
T(0_V)
\]

Si:

\[
T(0_V) \neq 0_W
\]

entonces no es TL.

Si:

\[
T(0_V)=0_W
\]

solo significa que sigue siendo candidata.

### Paso 2: probar suma

Tomar vectores genericos \(u,v \in V\) y verificar:

\[
T(u+v)=T(u)+T(v)
\]

### Paso 3: probar escalar

Tomar \(k \in \mathbb{R}\) y \(v \in V\), y verificar:

\[
T(kv)=kT(v)
\]

### Paso 4: concluir

- Si cumple suma y escalar, es TL.
- Si falla una de las dos, no es TL.

## Atajos utiles

- Si aparece una constante suelta, sospechar que no es TL.
- Si aparece una potencia, producto entre variables, modulo, raiz o condicion por partes, no asumir linealidad.
- Si cada componente es combinacion lineal de las variables y no hay constantes, suele ser TL.
- En espacios de polinomios o matrices, trabajar con elementos genericos.

## Mini ejemplos

### Candidato que suele ser TL

\[
T(x,y,z)=(x+z,\ y-2z)
\]

Cada componente es combinacion lineal de \(x,y,z\), sin terminos constantes.

### Descarte por constante

\[
T(x,y)=(2x-1,\ y)
\]

\[
T(0,0)=(-1,0)
\]

No es TL.

### Descarte por potencia

\[
T(a,b)=(a^2,\ b)
\]

No respeta \(T(kv)=kT(v)\) en general.

## Frase de parcial

"Para que sea transformacion lineal debe preservar suma y producto por escalar. Como se verifican ambas condiciones para vectores genericos, la aplicacion es TL."

O, si no lo es:

"No es transformacion lineal porque no cumple una condicion necesaria: la imagen del vector nulo no es el vector nulo."

## Ver tambien

- [[10_Transformaciones_Lineales/01_Definicion_y_propiedades_de_transformaciones_lineales]]
