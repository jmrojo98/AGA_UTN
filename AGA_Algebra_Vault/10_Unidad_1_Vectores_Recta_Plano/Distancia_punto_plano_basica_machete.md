---
title: "Distancia punto-plano básica - machete"
unidad: "Unidad 1"
tema: "Distancia punto-plano básica"
fuente: "[[10_Unidad_1_Vectores_Recta_Plano/05_Angulos_y_distancias.md]]"
estado: machete_revisado
ultima_revision: 2026-05-09
prioridad: "Media/Alta"
clasificacion: "Probablemente entra"
---

# Distancia punto-plano básica

Fuente original: [[10_Unidad_1_Vectores_Recta_Plano/05_Angulos_y_distancias.md]]

## 1. Qué es
Longitud del segmento perpendicular desde un punto \(A\) hasta un plano \(\pi\).
Se usa como herramienta básica, no como bloque largo de fórmulas.

## 2. Cómo reconocerlo
- Te dan \(A(x_A,y_A,z_A)\) y \(\pi: ax+by+cz+d=0\).
- Piden distancia de punto a plano.
- Puede aparecer indirectamente en simetría respecto de un plano.

## 3. Árbol de decisión
¿El plano está en forma general?
├─ Sí → usar fórmula directa.
└─ No → llevarlo a \(ax+by+cz+d=0\).

¿Piden solo distancia?
├─ Sí → aplicar fórmula.
└─ No → si piden proyección/simetría, consultar duda marcada en prioridad.

## 4. Procedimiento típico
Identificar \(a,b,c,d\) y \(A\) →
\[
dist(A,\pi)=\frac{|ax_A+by_A+cz_A+d|}{\sqrt{a^2+b^2+c^2}}
\]

## 5. Trampas frecuentes
- No olvidar valor absoluto.
- El denominador usa la norma del normal, no del punto.
- Si el punto pertenece al plano, la distancia da \(0\).

## 6. Ejemplo mínimo
La fuente deduce y usa:
\[
dist(A,\pi)=\frac{|a x_A+b y_A+c z_A+d|}{\sqrt{a^2+b^2+c^2}}
\]

## 7. Mini machete
Distancia punto-plano = valor del plano en el punto / norma del normal.
