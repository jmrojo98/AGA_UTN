---
title: "Operaciones con subespacios - machete"
unidad: "Unidad 3"
tema: "Operaciones con subespacios"
fuente: "[[30_Unidad_3_Espacios_Vectoriales/03_Operaciones_con_subespacios.md]]"
estado: machete_revisado
ultima_revision: 2026-05-09
prioridad: "Alta"
clasificacion: "Probablemente entra"
---

# Operaciones con subespacios

Fuente original: [[30_Unidad_3_Espacios_Vectoriales/03_Operaciones_con_subespacios.md]]

## 1. Qué es
Operaciones principales: intersección, suma, suma directa y complemento ortogonal.

## 2. Cómo reconocerlo
- Piden \(S\cap T\), \(S+T\), \(S\oplus T\) o \(S^\perp\).
- Subespacios definidos por ecuaciones o generadores.
- Piden base/dimensión del resultado.

## 3. Árbol de decisión
¿Es intersección?
├─ Sí → imponer condiciones simultáneas.
└─ No → mirar si es suma.

¿Es suma?
├─ Sí → combinar generadores de ambos.
└─ Si piden directa → revisar intersección.

## 4. Procedimiento típico
Identificar operación → pasar subespacios a forma manejable → resolver sistema o juntar generadores → extraer base.

## 5. Trampas frecuentes
- \(S\cup T\) no suele ser subespacio; la operación relevante es suma.
- En suma, puede haber generadores redundantes.
- Para suma directa, mirar intersección.

## 6. Ejemplo mínimo
La fuente organiza la unidad en: Intersección, Suma de subespacios, Suma directa, Producto interno y Complemento ortogonal.

## 7. Mini machete
Intersección = condiciones juntas. Suma = combinaciones de generadores.
