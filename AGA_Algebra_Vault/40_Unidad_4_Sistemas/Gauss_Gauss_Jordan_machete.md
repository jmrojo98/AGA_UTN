---
title: "Gauss / Gauss-Jordan - machete"
unidad: "Unidad 4"
tema: "Gauss / Gauss-Jordan"
fuente: "[[40_Unidad_4_Sistemas/01_Rango_y_sistemas_de_ecuaciones_lineales.md]], [[30_Unidad_3_Espacios_Vectoriales/02_Conjunto_generador_LI_LD_base_y_dimension.md]]"
estado: machete_revisado
ultima_revision: 2026-05-09
prioridad: "Muy alta"
clasificacion: "Seguro entra"
---

# Gauss / Gauss-Jordan

Fuente original: [[40_Unidad_4_Sistemas/01_Rango_y_sistemas_de_ecuaciones_lineales.md]], [[30_Unidad_3_Espacios_Vectoriales/02_Conjunto_generador_LI_LD_base_y_dimension.md]]

## 1. Qué es
Método de operaciones elementales por filas para llevar una matriz a forma escalonada y leer rango, compatibilidad o soluciones.

## 2. Cómo reconocerlo
- Piden resolver sistema o hallar rango.
- Aparecen matrices ampliadas.
- Hay que obtener pivotes y variables libres.

## 3. Árbol de decisión
¿Querés rango?
├─ Sí → escalonar y contar filas no nulas.
└─ No → si es sistema, usar matriz ampliada.

¿Aparece fila contradictoria?
├─ Sí → SI.
└─ No → mirar pivotes vs incógnitas.

## 4. Procedimiento típico
Armar matriz → operaciones elementales por filas → forma escalonada → leer pivotes, contradicciones y variables libres.

## 5. Trampas frecuentes
- No cambiar el conjunto solución: usar operaciones elementales válidas.
- Una fila \(0=0\) no contradice; una fila \(0=c,\ c\ne0\) sí.
- Variables sin pivote son libres.

## 6. Ejemplo mínimo
La fuente usa operaciones elementales para obtener matriz escalonada equivalente y conservar el rango.

## 7. Mini machete
Escalonar no es el final: hay que interpretar filas.
