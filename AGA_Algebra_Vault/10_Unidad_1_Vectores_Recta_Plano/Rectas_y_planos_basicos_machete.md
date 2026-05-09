---
title: "Rectas y planos básicos - machete"
unidad: "Unidad 1"
tema: "Rectas y planos básicos"
fuente: "[[10_Unidad_1_Vectores_Recta_Plano/07_Recta_en_R3.md]], [[10_Unidad_1_Vectores_Recta_Plano/04_Ecuaciones_del_plano.md]]"
estado: machete_revisado
ultima_revision: 2026-05-09
prioridad: "Muy alta"
clasificacion: "Seguro entra"
---

# Rectas y planos básicos

Fuente original: [[10_Unidad_1_Vectores_Recta_Plano/07_Recta_en_R3.md]], [[10_Unidad_1_Vectores_Recta_Plano/04_Ecuaciones_del_plano.md]]

## 1. Qué es
Recta: puntos alineados con un vector director.
Plano: puntos que verifican una ecuación con vector normal.

## 2. Cómo reconocerlo
- “Hallar ecuación de la recta/plano”.
- “Pasa por...” y “tiene dirección/normal...”.
- “Plano determinado por puntos” o “recta intersección de planos”.

## 3. Árbol de decisión
¿Piden recta?
├─ Punto + vector director → \((x,y,z)=P_0+\lambda\vec v\).
└─ Dos planos → resolver sistema y obtener punto + vector director.

¿Piden plano?
├─ Punto + normal → \(a(x-x_0)+b(y-y_0)+c(z-z_0)=0\).
└─ Tres puntos → formar dos vectores y usar \(\vec n=\vec u\times\vec v\).

## 4. Procedimiento típico
Identificar datos → elegir forma conveniente → armar ecuación → si hace falta pasar a general.

## 5. Trampas frecuentes
- Vector director de recta no es normal del plano.
- Para un plano con tres puntos, primero formar dos vectores del plano.
- En recta como intersección de planos, no alcanza copiar las dos ecuaciones: buscá forma vectorial si la piden.

## 6. Ejemplo mínimo
Fuente recta:
\[
(x,y,z)=P_0+\lambda\vec v
\]
Fuente plano:
\[
a(x-x_0)+b(y-y_0)+c(z-z_0)=0
\]

## 7. Mini machete
Recta = punto + dirección. Plano = punto + normal.
