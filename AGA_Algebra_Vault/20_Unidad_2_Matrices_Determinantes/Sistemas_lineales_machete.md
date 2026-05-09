---
title: "Sistemas lineales - machete"
unidad: "Unidad 2 / Unidad 4"
tema: "Sistemas lineales"
fuente: "[[20_Unidad_2_Matrices_Determinantes/03_Matrices_y_sistemas_de_ecuaciones_lineales.md]], [[40_Unidad_4_Sistemas/01_Rango_y_sistemas_de_ecuaciones_lineales.md]]"
estado: machete_revisado
ultima_revision: 2026-05-09
prioridad: "Muy alta"
clasificacion: "Seguro entra"
---

# Sistemas lineales

Fuente original: [[20_Unidad_2_Matrices_Determinantes/03_Matrices_y_sistemas_de_ecuaciones_lineales.md]], [[40_Unidad_4_Sistemas/01_Rango_y_sistemas_de_ecuaciones_lineales.md]]

## 1. Qué es
Sistema de ecuaciones lineales escrito como \(AX=B\).
Puede ser SCD, SCI o SI.

## 2. Cómo reconocerlo
- Varias ecuaciones lineales con incógnitas.
- Piden forma matricial.
- Piden clasificar o resolver.

## 3. Árbol de decisión
¿Es cuadrado \(n\times n\)?
├─ Sí → mirar \(\det(A)\).
└─ No → usar rango/Gauss.

¿\(\det(A)\ne0\)?
├─ Sí → SCD.
└─ No → puede ser SCI o SI; hay que seguir analizando.

## 4. Procedimiento típico
Armar \(A,X,B\) → si cuadrado, calcular \(\det(A)\) → si no decide, reducir por Gauss/rango.

## 5. Trampas frecuentes
- \(\det(A)=0\) no significa automáticamente SCI.
- Sistema homogéneo siempre es compatible.
- No confundir matriz de coeficientes \(A\) con ampliada.

## 6. Ejemplo mínimo
Fuente:
\[
AX=B
\]
y si \(A\in\mathbb R^{n\times n}\):
\[
\det(A)\ne0\Rightarrow \text{Sistema compatible determinado}
\]

## 7. Mini machete
\(\det\ne0\) decide SCD; \(\det=0\) obliga a seguir.
