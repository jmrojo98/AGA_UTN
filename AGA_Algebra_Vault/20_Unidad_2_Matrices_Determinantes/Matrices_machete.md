---
title: "Matrices - machete"
unidad: "Unidad 2"
tema: "Matrices"
fuente: "[[20_Unidad_2_Matrices_Determinantes/01_Matrices.md]]"
estado: machete_revisado
ultima_revision: 2026-05-09
prioridad: "Muy alta"
clasificacion: "Seguro entra"
---

# Matrices

Fuente original: [[20_Unidad_2_Matrices_Determinantes/01_Matrices.md]]

## 1. Qué es
Ordenamiento rectangular de escalares en \(m\) filas y \(n\) columnas.
Se anota \(A\in\mathbb R^{m\times n}\).

## 2. Cómo reconocerlo
- Te dan una tabla de números.
- Preguntan orden, fila, columna, matriz nula, identidad o cuadrada.
- Piden igualdad entre matrices.

## 3. Árbol de decisión
¿La matriz es \(m\times n\)?
├─ \(m=n\) → cuadrada: puede tener identidad, inversa, determinante.
└─ \(m\ne n\) → rectangular: no tiene determinante.

¿Comparan matrices?
├─ Mismo orden → comparar entrada a entrada.
└─ Distinto orden → no son iguales.

## 4. Procedimiento típico
Leer orden → ubicar filas/columnas → identificar tipo → aplicar operación válida por dimensión.

## 5. Trampas frecuentes
- No existe determinante de matriz rectangular.
- Igualdad exige mismo orden y mismos elementos.
- Vector columna/fila son matrices particulares.

## 6. Ejemplo mínimo
La fuente define matriz nula como aquella cuyos elementos son todos ceros y la simboliza con \(O\).

## 7. Mini machete
Antes de operar matrices: mirar dimensiones.
