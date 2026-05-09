---
title: "Matriz transpuesta - machete"
unidad: "Unidad 2"
tema: "Matriz transpuesta"
fuente: "[[20_Unidad_2_Matrices_Determinantes/01_Matrices.md]]"
estado: machete_revisado
ultima_revision: 2026-05-09
prioridad: "Alta"
clasificacion: "Seguro entra"
---

# Matriz transpuesta

Fuente original: [[20_Unidad_2_Matrices_Determinantes/01_Matrices.md]]

## 1. Qué es
La traspuesta de \(A\in\mathbb R^{m\times n}\), indicada \(A^t\), intercambia filas por columnas.

## 2. Cómo reconocerlo
- Aparece \(A^t\), \((A+B)^t\), \((AB)^t\).
- Piden verificar propiedades de trasposición.
- Matriz pasa de \(m\times n\) a \(n\times m\).

## 3. Árbol de decisión
¿Solo piden \(A^t\)?
├─ Sí → filas de \(A\) pasan a columnas.
└─ No → mirar propiedad.

¿Es producto?
├─ Sí → \((AB)^t=B^tA^t\).
└─ No → aplicar suma/escalar si corresponde.

## 4. Procedimiento típico
Cambiar filas por columnas → chequear dimensiones → en productos invertir el orden.

## 5. Trampas frecuentes
- En \((AB)^t\) se invierte el orden.
- No confundir transpuesta con inversa.
- Si \(A\) es \(m\times n\), \(A^t\) es \(n\times m\).

## 6. Ejemplo mínimo
La fuente verifica:
\[
(AB)^t=B^tA^t
\]

## 7. Mini machete
Transponer producto invierte el orden.
