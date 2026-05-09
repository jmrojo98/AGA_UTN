---
title: "Independencia lineal y dependencia lineal - machete"
unidad: "Unidad 3"
tema: "Independencia lineal y dependencia lineal"
fuente: "[[30_Unidad_3_Espacios_Vectoriales/02_Conjunto_generador_LI_LD_base_y_dimension.md]]"
estado: machete_revisado
ultima_revision: 2026-05-09
prioridad: "Alta"
clasificacion: "Seguro entra"
---

# Independencia lineal y dependencia lineal

Fuente original: [[30_Unidad_3_Espacios_Vectoriales/02_Conjunto_generador_LI_LD_base_y_dimension.md]]

## 1. Qué es
Un conjunto es LI si la única combinación lineal que da cero es la trivial.
Es LD si hay una combinación no trivial que da cero.

## 2. Cómo reconocerlo
- “Decidir si el conjunto es LI o LD”.
- “Algún vector es combinación de los demás”.
- Conjunto con más vectores que la dimensión del espacio.

## 3. Árbol de decisión
Planteá \(\alpha_1v_1+\cdots+\alpha_rv_r=0\).
├─ Única solución: todos \(\alpha_i=0\) → LI.
└─ Hay solución no trivial → LD.

¿El conjunto contiene al vector nulo?
├─ Sí → LD.
└─ No → seguir con sistema.

## 4. Procedimiento típico
Armar sistema homogéneo → resolver → mirar si es SCD o SCI.
SCD → LI. SCI → LD.

## 5. Trampas frecuentes
- En homogéneos siempre existe la solución trivial; la pregunta es si hay otra.
- Más vectores que la dimensión del espacio implica LD.
- Un solo vector no nulo es LI; un conjunto con el vector nulo es LD.

## 6. Ejemplo mínimo
La fuente plantea:
\[
k_1v_1+k_2v_2+\cdots+k_rv_r=0_V
\]
Si hay soluciones además de la trivial, el conjunto es LD.

## 7. Mini machete
LI = cero solo con escalares cero.
