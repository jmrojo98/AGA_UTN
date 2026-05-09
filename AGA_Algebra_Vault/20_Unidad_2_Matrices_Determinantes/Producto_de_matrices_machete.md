---
title: "Producto de matrices - machete"
unidad: "Unidad 2"
tema: "Producto de matrices"
fuente: "[[20_Unidad_2_Matrices_Determinantes/01_Matrices.md]]"
estado: machete_revisado
ultima_revision: 2026-05-09
prioridad: "Muy alta"
clasificacion: "Seguro entra"
---

# Producto de matrices

Fuente original: [[20_Unidad_2_Matrices_Determinantes/01_Matrices.md]]

## 1. Qué es
Si \(A\in\mathbb R^{m\times n}\) y \(B\in\mathbb R^{n\times p}\), entonces \(AB\in\mathbb R^{m\times p}\).
Cada entrada sale de fila por columna.

## 2. Cómo reconocerlo
- Piden \(AB\), \(BA\), \(A^2\), \(AX=B\).
- Hay que decidir si el producto existe.
- Se usa para escribir sistemas en forma matricial.

## 3. Árbol de decisión
¿Columnas de \(A\) = filas de \(B\)?
├─ Sí → \(AB\) existe.
└─ No → \(AB\) no está definido.

¿Piden \(BA\)?
├─ Sí → chequear dimensiones otra vez.
└─ No → calcular solo el producto pedido.

## 4. Procedimiento típico
Dimensiones → resultado \(m\times p\) → entrada \(c_{ij}\) = fila \(i\) de \(A\) por columna \(j\) de \(B\).

## 5. Trampas frecuentes
- No multiplicar elemento a elemento.
- \(AB\) puede existir y \(BA\) no.
- Aunque existan ambos, normalmente \(AB\ne BA\).

## 6. Ejemplo mínimo
Fuente:
\[
AB=C\in\mathbb R^{m\times p}\quad |\quad c_{ij}=\sum_{k=1}^{n}a_{ik}b_{kj}
\]

## 7. Mini machete
Fila por columna; el tamaño interno desaparece.
