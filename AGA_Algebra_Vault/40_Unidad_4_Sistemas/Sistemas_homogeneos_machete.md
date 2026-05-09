---
title: "Sistemas homogéneos - machete"
unidad: "Unidad 4"
tema: "Sistemas homogéneos"
fuente: "[[40_Unidad_4_Sistemas/02_Relaciones_entre_soluciones_de_AX_B_y_AX_0_variables_libres.md]], [[20_Unidad_2_Matrices_Determinantes/03_Matrices_y_sistemas_de_ecuaciones_lineales.md]]"
estado: machete_revisado
ultima_revision: 2026-05-09
prioridad: "Muy alta"
clasificacion: "Seguro entra"
---

# Sistemas homogéneos

Fuente original: [[40_Unidad_4_Sistemas/02_Relaciones_entre_soluciones_de_AX_B_y_AX_0_variables_libres.md]], [[20_Unidad_2_Matrices_Determinantes/03_Matrices_y_sistemas_de_ecuaciones_lineales.md]]

## 1. Qué es
Sistema de la forma \(AX=0\).
Siempre es compatible porque tiene la solución trivial \(X=0\).

## 2. Cómo reconocerlo
- Todos los términos independientes son cero.
- Piden espacio solución, espacio nulo o solución trivial/no trivial.
- Piden dimensión del espacio solución.

## 3. Árbol de decisión
¿Es homogéneo?
├─ Sí → compatible seguro.
└─ No → analizar como \(AX=B\).

¿\(rg(A)=n\)?
├─ Sí → única solución: \(X=0\).
└─ No → infinitas soluciones.

## 4. Procedimiento típico
Escalonar \(A\) → hallar rango → calcular variables libres \(n-rg(A)\) → parametrizar solución.

## 5. Trampas frecuentes
- Homogéneo nunca es incompatible.
- Solución trivial no implica que sea la única.
- La dimensión del espacio solución coincide con número de variables libres.

## 6. Ejemplo mínimo
Fuente:
\[
\dim(S_h)=n-rg(A)
\]
donde \(S_h\) es el espacio solución de \(AX=0\).

## 7. Mini machete
Homogéneo: compatible siempre; si falta rango, aparecen libres.
