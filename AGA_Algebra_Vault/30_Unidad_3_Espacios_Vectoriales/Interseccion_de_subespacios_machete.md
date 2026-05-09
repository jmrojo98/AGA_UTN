---
title: "Intersección de subespacios - machete"
unidad: "Unidad 3"
tema: "Intersección de subespacios"
fuente: "[[30_Unidad_3_Espacios_Vectoriales/03_Operaciones_con_subespacios.md]]"
estado: machete_revisado
ultima_revision: 2026-05-09
prioridad: "Muy alta"
clasificacion: "Seguro entra"
---

# Intersección de subespacios

Fuente original: [[30_Unidad_3_Espacios_Vectoriales/03_Operaciones_con_subespacios.md]]

## 1. Qué es
\(S\cap T\) es el conjunto de vectores que pertenecen simultáneamente a \(S\) y a \(T\).
La fuente demuestra que la intersección de subespacios es subespacio.

## 2. Cómo reconocerlo
- Piden \(S\cap T\).
- Dos subespacios definidos por ecuaciones o generadores.
- Piden base y dimensión de la intersección.

## 3. Árbol de decisión
¿Ambos están por ecuaciones?
├─ Sí → juntar todas las ecuaciones y resolver.
└─ No → pasar generadores a forma paramétrica o ecuaciones.

¿Piden base?
├─ Sí → parametrizar solución.
└─ No → describir conjunto intersección.

## 4. Procedimiento típico
Imponer condiciones de ambos subespacios → resolver sistema → escribir solución paramétrica → extraer base.

## 5. Trampas frecuentes
- Intersección no es unión.
- Si solo queda el vector nulo, dimensión \(0\).
- Si hay parámetros libres, cada parámetro aporta un vector generador.

## 6. Ejemplo mínimo
La fuente trabaja intersecciones resolviendo condiciones simultáneas de subespacios y luego escribiendo el conjunto solución.

## 7. Mini machete
Intersección = cumplir todo a la vez.
