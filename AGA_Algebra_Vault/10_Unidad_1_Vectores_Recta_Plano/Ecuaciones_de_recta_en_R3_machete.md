---
title: "Ecuaciones de recta en R3 - machete"
unidad: "Unidad 1"
tema: "Ecuaciones de recta en R3"
fuente: "[[10_Unidad_1_Vectores_Recta_Plano/07_Recta_en_R3.md]]"
estado: machete_revisado
ultima_revision: 2026-05-09
prioridad: "Muy alta"
clasificacion: "Seguro entra"
---

# Ecuaciones de recta en R3

Fuente original: [[10_Unidad_1_Vectores_Recta_Plano/07_Recta_en_R3.md]]

## 1. Qué es
Una recta en \(\mathbb R^3\) queda determinada por un punto \(P_0\) y un vector director \(\vec v\).

## 2. Cómo reconocerlo
- Te dan punto y dirección.
- Te dan dos puntos.
- Te dan dos planos y dicen que la recta es su intersección.

## 3. Árbol de decisión
¿Tenés punto y vector?
├─ Sí → escribir forma vectorial.
└─ No → buscar cómo construirlos.

¿Tenés dos puntos?
├─ Sí → \(\vec v=\overrightarrow{P_1P_2}\).
└─ No → si hay dos planos, fijar una variable y resolver para un punto.

## 4. Procedimiento típico
Punto \(P_0=(x_0,y_0,z_0)\) + director \(\vec v=(a,b,c)\) →
\[
(x,y,z)=(x_0,y_0,z_0)+\lambda(a,b,c)
\]
→ paramétricas:
\[
x=x_0+\lambda a,\quad y=y_0+\lambda b,\quad z=z_0+\lambda c
\]

## 5. Trampas frecuentes
- En simétricas, si una componente del director es \(0\), esa variable queda constante.
- Si la recta viene como intersección de planos, necesitás un punto y un director.
- No mezclar parámetro de una recta con parámetro de otra.

## 6. Ejemplo mínimo
La fuente usa:
\[
{r}:\left(x,y,z\right)=P_0+\lambda\vec v
\]
y muestra que una recta también puede definirse como intersección de dos planos.

## 7. Mini machete
Para recta, buscá siempre: un punto + un vector director.
