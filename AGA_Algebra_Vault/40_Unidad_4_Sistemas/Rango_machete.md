---
title: "Rango - machete"
unidad: "Unidad 4"
tema: "Rango"
fuente: "[[40_Unidad_4_Sistemas/01_Rango_y_sistemas_de_ecuaciones_lineales.md]]"
estado: machete_revisado
ultima_revision: 2026-05-09
prioridad: "Muy alta"
clasificacion: "Seguro entra"
---

# Rango

Fuente original: [[40_Unidad_4_Sistemas/01_Rango_y_sistemas_de_ecuaciones_lineales.md]]

## 1. Qué es
El rango de \(A\) es la dimensión del espacio fila y también del espacio columna.
\[
\dim(Fil(A))=\dim(Col(A))=rg(A)
\]

## 2. Cómo reconocerlo
- Piden \(rg(A)\).
- Piden compatibilidad por rango.
- Hay matriz escalonada, pivotes o filas no nulas.

## 3. Árbol de decisión
¿La matriz está escalonada?
├─ Sí → contar filas no nulas / pivotes.
└─ No → aplicar operaciones elementales por filas.

¿Es para un sistema \(AX=B\)?
├─ Sí → comparar \(rg(A)\) con \(rg(A')\).
└─ No → solo calcular rango.

## 4. Procedimiento típico
Escalonar por filas → contar filas no nulas → ese número es el rango.

## 5. Trampas frecuentes
- Matriz triangular no siempre está escalonada como la fuente advierte.
- Operaciones elementales por filas conservan el rango.
- La cantidad de columnas no es automáticamente el rango.

## 6. Ejemplo mínimo
La fuente: las filas no nulas de una matriz escalonada son LI; por eso el rango se obtiene contando filas no nulas.

## 7. Mini machete
Rango = cantidad de pivotes después de escalonar.
