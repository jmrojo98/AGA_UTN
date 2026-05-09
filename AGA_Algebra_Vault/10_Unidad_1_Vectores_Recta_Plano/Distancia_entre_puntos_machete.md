---
title: "Distancia entre puntos - machete"
unidad: "Unidad 1"
tema: "Distancia entre puntos"
fuente: "[[10_Unidad_1_Vectores_Recta_Plano/01_Introduccion_a_vectores_en_R3.md]]"
estado: machete_revisado
ultima_revision: 2026-05-09
prioridad: "Media"
clasificacion: "Probablemente entra"
---

# Distancia entre puntos

Fuente original: [[10_Unidad_1_Vectores_Recta_Plano/01_Introduccion_a_vectores_en_R3.md]]

## 1. Qué es
Distancia entre dos puntos de \(\mathbb R^3\).
Se obtiene como módulo del vector determinado por esos puntos.

## 2. Cómo reconocerlo
- Te dan dos puntos \(A\) y \(B\).
- Piden longitud de segmento o distancia.
- Aparece como paso dentro de geometría de rectas/planos.

## 3. Árbol de decisión
¿Tenés dos puntos?
├─ Sí → formar \(\overrightarrow{AB}=B-A\).
└─ No → primero obtener los puntos desde recta/plano.

¿Piden distancia?
├─ Sí → calcular norma de \(\overrightarrow{AB}\).
└─ No → usar el vector para otra construcción.

## 4. Procedimiento típico
\[
A(x_A,y_A,z_A),\quad B(x_B,y_B,z_B)
\]
\[
\overrightarrow{AB}=(x_B-x_A,\ y_B-y_A,\ z_B-z_A)
\]
\[
d(A,B)=\|\overrightarrow{AB}\|
\]

## 5. Trampas frecuentes
- Restar coordenadas en distinto orden cambia el vector, pero no la distancia.
- No confundir punto con vector posición.
- Si después se usa en plano/recta, conservar también el vector, no solo el número.

## 6. Ejemplo mínimo
La fuente trabaja “vector determinado por dos puntos” y luego “distancia entre dos puntos” como norma de ese vector.

## 7. Mini machete
Dos puntos → vector diferencia → norma.
