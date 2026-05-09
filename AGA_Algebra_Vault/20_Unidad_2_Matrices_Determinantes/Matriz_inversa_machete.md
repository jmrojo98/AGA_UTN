---
title: "Matriz inversa - machete"
unidad: "Unidad 2"
tema: "Matriz inversa"
fuente: "[[20_Unidad_2_Matrices_Determinantes/01_Matrices.md]], [[20_Unidad_2_Matrices_Determinantes/02_Determinante_de_una_matriz.md]]"
estado: machete_revisado
ultima_revision: 2026-05-09
prioridad: "Alta"
clasificacion: "Seguro entra"
---

# Matriz inversa

Fuente original: [[20_Unidad_2_Matrices_Determinantes/01_Matrices.md]], [[20_Unidad_2_Matrices_Determinantes/02_Determinante_de_una_matriz.md]]

## 1. Qué es
Una matriz cuadrada \(A\) es inversible si existe \(B\) tal que \(AB=BA=I\).
Esa matriz es \(A^{-1}\).

## 2. Cómo reconocerlo
- Piden decidir si una matriz tiene inversa.
- Aparece \(A^{-1}\), \(AX=B\), adjunta o determinante.
- Para cuadradas: \(\det(A)\ne0\) indica inversible.

## 3. Árbol de decisión
¿La matriz es cuadrada?
├─ No → no tiene inversa usual.
└─ Sí → calcular o analizar \(\det(A)\).

¿\(\det(A)\ne0\)?
├─ Sí → inversible.
└─ No → no inversible.

## 4. Procedimiento típico
Chequear cuadrada → calcular determinante → si no es cero, usar método disponible: adjunta, fórmula \(2\times2\) o resolución.

## 5. Trampas frecuentes
- No toda matriz cuadrada es inversible.
- \(A^{-1}\) no es \(1/A\).
- \((AB)^{-1}=B^{-1}A^{-1}\), orden invertido.

## 6. Ejemplo mínimo
Fuente:
\[
B\text{ es inversible}\Leftrightarrow \det(B)\ne0
\]
Para \(2\times2\), si \(\det(A)=ad-bc\ne0\), se puede calcular la inversa.

## 7. Mini machete
Inversa existe ⇔ matriz cuadrada con determinante no nulo.
