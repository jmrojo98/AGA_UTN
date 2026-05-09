---
title: "Ecuaciones del plano - machete"
unidad: "Unidad 1"
tema: "Ecuaciones del plano"
fuente: "[[10_Unidad_1_Vectores_Recta_Plano/04_Ecuaciones_del_plano.md]]"
estado: machete_revisado
ultima_revision: 2026-05-09
prioridad: "Muy alta"
clasificacion: "Seguro entra"
---

# Ecuaciones del plano

Fuente original: [[10_Unidad_1_Vectores_Recta_Plano/04_Ecuaciones_del_plano.md]]

## 1. Qué es
Un plano se describe con un punto y un vector normal \(\vec n=(a,b,c)\).
Forma general: \(ax+by+cz+d=0\).

## 2. Cómo reconocerlo
- “Plano que pasa por...” y “normal a...”.
- “Plano determinado por tres puntos”.
- “Ecuación general / segmentaria / paramétrica del plano”.

## 3. Árbol de decisión
¿Tenés normal \(\vec n\) y punto \(P_0\)?
├─ Sí → usar \(a(x-x_0)+b(y-y_0)+c(z-z_0)=0\).
└─ No → construir \(\vec n\).

¿Tenés tres puntos?
├─ Sí → dos vectores del plano → \(\vec n=\vec u\times\vec v\).
└─ No → si tenés dos direcciones del plano, cruzarlas.

## 4. Procedimiento típico
Normal + punto → ecuación punto-normal → desarrollar → hallar \(d\) si hace falta.

## 5. Trampas frecuentes
- Para hallar \(d\), reemplazar un punto del plano.
- Tres puntos alineados no determinan un plano único.
- La normal es perpendicular al plano, no una dirección del plano.

## 6. Ejemplo mínimo
Fuente: si el plano tiene normal \(\vec n=(a,b,c)\) y pasa por \(M(x_0,y_0,z_0)\):
\[
a(x-x_0)+b(y-y_0)+c(z-z_0)=0
\]

## 7. Mini machete
Plano = normal + punto. Si no hay normal, fabricarla con producto vectorial.
