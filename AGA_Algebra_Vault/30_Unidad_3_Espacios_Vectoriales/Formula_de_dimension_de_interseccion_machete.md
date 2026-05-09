---
title: "Fórmula de dimensión de intersección - machete"
unidad: "Unidad 3"
tema: "Fórmula de dimensión de intersección"
fuente: "[[30_Unidad_3_Espacios_Vectoriales/03_Operaciones_con_subespacios.md]]"
estado: machete_revisado
ultima_revision: 2026-05-09
prioridad: "Alta"
clasificacion: "Probablemente entra"
---

# Fórmula de dimensión de intersección

Fuente original: [[30_Unidad_3_Espacios_Vectoriales/03_Operaciones_con_subespacios.md]]

## 1. Qué es
Relación entre dimensiones de dos subespacios, su suma y su intersección.

## 2. Cómo reconocerlo
- Te dan dimensiones de \(S\), \(T\), \(S+T\) o \(S\cap T\).
- Piden hallar una dimensión faltante.
- Aparece “teorema de la dimensión de la suma”.

## 3. Árbol de decisión
¿Tenés tres de las cuatro dimensiones?
├─ Sí → despejar la faltante.
└─ No → calcular base/dimensión de algún subespacio.

¿La suma es directa?
├─ Sí → \(\dim(S\cap T)=0\).
└─ No → usar fórmula completa.

## 4. Procedimiento típico
\[
\dim(S+T)=\dim(S)+\dim(T)-\dim(S\cap T)
\]
→ reemplazar datos → despejar.

## 5. Trampas frecuentes
- No sumar dimensiones sin restar la intersección.
- Si intersección no es trivial, hay vectores contados dos veces.
- Verificar que todas las dimensiones sean del mismo espacio ambiente.

## 6. Ejemplo mínimo
La fuente presenta el “Teorema de la dimensión de la suma” y lo aplica con un ejemplo de subespacios.

## 7. Mini machete
Dim suma = dim uno + dim otro - dim intersección.
