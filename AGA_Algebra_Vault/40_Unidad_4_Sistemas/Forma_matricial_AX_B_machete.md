---
title: "Forma matricial AX=B - machete"
unidad: "Unidad 4"
tema: "Forma matricial \\(AX=B\\)"
fuente: "[[20_Unidad_2_Matrices_Determinantes/03_Matrices_y_sistemas_de_ecuaciones_lineales.md]], [[40_Unidad_4_Sistemas/02_Relaciones_entre_soluciones_de_AX_B_y_AX_0_variables_libres.md]]"
estado: machete_revisado
ultima_revision: 2026-05-09
prioridad: "Alta"
clasificacion: "Seguro entra"
---

# Forma matricial \(AX=B\)

Fuente original: [[20_Unidad_2_Matrices_Determinantes/03_Matrices_y_sistemas_de_ecuaciones_lineales.md]], [[40_Unidad_4_Sistemas/02_Relaciones_entre_soluciones_de_AX_B_y_AX_0_variables_libres.md]]

## 1. Qué es
Forma compacta de escribir un sistema lineal:
\[
A X = B
\]
\(A\): coeficientes, \(X\): incógnitas, \(B\): términos independientes.

## 2. Cómo reconocerlo
- Piden expresar sistema como \(AX=B\).
- Piden homogéneo asociado \(AX=0\).
- Piden relacionar solución particular y homogénea.

## 3. Árbol de decisión
¿Tenés sistema de ecuaciones?
├─ Sí → armar \(A\), \(X\), \(B\).
└─ No → si ya está en matriz, identificar cada parte.

¿\(B=0\)?
├─ Sí → sistema homogéneo.
└─ No → no homogéneo; homogéneo asociado es \(AX=0\).

## 4. Procedimiento típico
Ordenar incógnitas → matriz \(A\) con coeficientes → columna \(X\) con incógnitas → columna \(B\) con términos independientes.

## 5. Trampas frecuentes
- Mantener siempre el mismo orden de incógnitas.
- No mezclar matriz de coeficientes con matriz ampliada.
- Para no homogéneo, solución general: particular + homogénea.

## 6. Ejemplo mínimo
Fuente:
\[
AX=B
\]
y para no homogéneo:
\[
S = X_p + S_h
\]

## 7. Mini machete
Sistema = coeficientes \(A\), incógnitas \(X\), independientes \(B\).
