---
title: "Coordenadas en una base - machete"
unidad: "Unidad 3"
tema: "Coordenadas en una base"
fuente: "[[30_Unidad_3_Espacios_Vectoriales/02_Conjunto_generador_LI_LD_base_y_dimension.md]]"
estado: machete_revisado
ultima_revision: 2026-05-09
prioridad: "Alta"
clasificacion: "Seguro entra"
---

# Coordenadas en una base

Fuente original: [[30_Unidad_3_Espacios_Vectoriales/02_Conjunto_generador_LI_LD_base_y_dimension.md]]

## 1. Qué es
Los escalares que permiten escribir un vector \(u\) como combinación lineal ordenada de los vectores de una base \(B\).

## 2. Cómo reconocerlo
- Piden \([u]_B\).
- Te dan base \(B=\{v_1,\dots,v_n\}\) y vector \(u\).
- Piden reconstruir \(u\) desde sus coordenadas.

## 3. Árbol de decisión
¿Tenés \(u\) y la base \(B\)?
├─ Sí → plantear \(u=\alpha_1v_1+\cdots+\alpha_nv_n\).
└─ No → si tenés coordenadas, reconstruir \(u\).

¿El orden de la base cambia?
├─ Sí → cambian las coordenadas.
└─ No → resolver sistema.

## 4. Procedimiento típico
Armar combinación lineal → igualar componentes → resolver escalares → escribir \([u]_B=(\alpha_1,\dots,\alpha_n)\).

## 5. Trampas frecuentes
- Las bases son conjuntos ordenados para coordenadas.
- En base canónica, coordenadas coinciden con componentes.
- No mezclar \([u]_B\) con el vector \(u\).

## 6. Ejemplo mínimo
La fuente define:
\[
u=k_1v_1+k_2v_2+\cdots+k_nv_n
\]
Los escalares \(k_i\) son las coordenadas de \(u\) respecto de \(B\).

## 7. Mini machete
Coordenadas = escalares de la combinación en esa base y en ese orden.
