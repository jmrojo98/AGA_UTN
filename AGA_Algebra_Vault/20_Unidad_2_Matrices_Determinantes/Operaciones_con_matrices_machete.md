---
title: "Operaciones con matrices - machete"
unidad: "Unidad 2"
tema: "Operaciones con matrices"
fuente: "[[20_Unidad_2_Matrices_Determinantes/01_Matrices.md]]"
estado: machete_revisado
ultima_revision: 2026-05-09
prioridad: "Muy alta"
clasificacion: "Seguro entra"
---

# Operaciones con matrices

Fuente original: [[20_Unidad_2_Matrices_Determinantes/01_Matrices.md]]

## 1. Qué es
Suma de matrices, producto por escalar y producto de matrices cuando las dimensiones lo permiten.

## 2. Cómo reconocerlo
- Piden \(A+B\), \(\alpha A\), \(AB\), \(A^t\), \(A^{-1}\).
- Hay que chequear si la operación está definida.
- Aparecen propiedades tipo distributiva, asociativa o no conmutatividad.

## 3. Árbol de decisión
¿Es suma/resta?
├─ Mismo orden → operar entrada a entrada.
└─ Distinto orden → no está definida.

¿Es producto por escalar?
├─ Sí → multiplicar cada entrada.
└─ No → revisar si es producto de matrices.

## 4. Procedimiento típico
Identificar operación → chequear dimensiones → operar entrada a entrada o por fila-columna.

## 5. Trampas frecuentes
- La suma exige mismo tamaño.
- Producto de matrices no es entrada por entrada.
- En general \(AB\ne BA\), y puede existir uno pero no el otro.

## 6. Ejemplo mínimo
La fuente muestra suma, producto por escalar y luego producto de matrices como operaciones separadas.

## 7. Mini machete
Suma: mismo tamaño. Producto: columnas de la primera = filas de la segunda.
