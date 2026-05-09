---
title: "Subespacios - machete"
unidad: "Unidad 3"
tema: "Subespacios"
fuente: "[[30_Unidad_3_Espacios_Vectoriales/01_Espacios_y_subespacios_vectoriales.md]]"
estado: machete_revisado
ultima_revision: 2026-05-09
prioridad: "Muy alta"
clasificacion: "Seguro entra"
---

# Subespacios

Fuente original: [[30_Unidad_3_Espacios_Vectoriales/01_Espacios_y_subespacios_vectoriales.md]]

## 1. Qué es
Un subconjunto \(S\) de un espacio vectorial \(V\) que también es espacio vectorial con las mismas operaciones.

## 2. Cómo reconocerlo
- Piden decidir si un conjunto es subespacio.
- Conjunto definido por ecuaciones o condiciones.
- Aparecen planos/rectas que pasan o no por el origen.

## 3. Árbol de decisión
¿Contiene al vector nulo?
├─ No → no es subespacio.
└─ Sí → seguir.

¿Es cerrado por suma y producto por escalar?
├─ Sí → subespacio.
└─ No → no es subespacio.

## 4. Procedimiento típico
Probar \(0\in S\) → tomar dos vectores genéricos de \(S\) → sumar → multiplicar por escalar → verificar si siguen en \(S\).

## 5. Trampas frecuentes
- Si no contiene al cero, cortar: no es subespacio.
- Una recta/plano debe pasar por el origen para ser subespacio de \(\mathbb R^3\).
- No alcanza verificar con un ejemplo particular.

## 6. Ejemplo mínimo
La fuente resume condiciones necesarias y suficientes: contener al nulo, ser cerrado por suma y por producto por escalar.

## 7. Mini machete
Cero + cierre por suma + cierre por escalar.
