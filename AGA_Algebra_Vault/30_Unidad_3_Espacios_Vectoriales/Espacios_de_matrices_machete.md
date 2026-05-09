---
title: "Espacios de matrices - machete"
unidad: "Unidad 3"
tema: "Espacios de matrices"
fuente: "[[30_Unidad_3_Espacios_Vectoriales/02_Conjunto_generador_LI_LD_base_y_dimension.md]], [[20_Unidad_2_Matrices_Determinantes/01_Matrices.md]]"
estado: machete_revisado
ultima_revision: 2026-05-09
prioridad: "Alta"
clasificacion: "Seguro entra"
---

# Espacios de matrices

Fuente original: [[30_Unidad_3_Espacios_Vectoriales/02_Conjunto_generador_LI_LD_base_y_dimension.md]], [[20_Unidad_2_Matrices_Determinantes/01_Matrices.md]]

## 1. Qué es
Espacios vectoriales cuyos elementos son matrices.
Ejemplo fuente: \(V=\mathbb R^{3\times2}\).

## 2. Cómo reconocerlo
- Vectores escritos como matrices.
- Piden base/dimensión de matrices simétricas o antisimétricas.
- Condiciones sobre entradas de la matriz.

## 3. Árbol de decisión
¿Es todo \(\mathbb R^{m\times n}\)?
├─ Sí → dimensión \(mn\).
└─ No → usar condiciones para parametrizar.

¿Piden subespacio de matrices?
├─ Sí → escribir matriz genérica y aplicar condiciones.
└─ No → tratar matrices como vectores.

## 4. Procedimiento típico
Matriz genérica → imponer condiciones → expresar como combinación de matrices básicas → base y dimensión.

## 5. Trampas frecuentes
- No confundir tamaño de matriz con dimensión del espacio.
- \(\mathbb R^{3\times2}\) tiene dimensión \(6\), no \(3\) ni \(2\).
- En simétricas, las entradas espejadas no son independientes.

## 6. Ejemplo mínimo
La fuente encuentra seis matrices LI que generan \(V=\mathbb R^{3\times2}\), por lo tanto:
\[
\dim(\mathbb R^{3\times2})=6
\]

## 7. Mini machete
Matriz genérica + parámetros libres = dimensión.
