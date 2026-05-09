---
title: "Producto escalar para ángulos/perpendicularidad - machete"
unidad: "Unidad 1"
tema: "Producto escalar para ángulos/perpendicularidad"
fuente: "[[10_Unidad_1_Vectores_Recta_Plano/02_Producto_escalar_en_R3.md]]"
estado: machete_revisado
ultima_revision: 2026-05-09
prioridad: "Alta"
clasificacion: "Seguro entra"
---

# Producto escalar para ángulos/perpendicularidad

Fuente original: [[10_Unidad_1_Vectores_Recta_Plano/02_Producto_escalar_en_R3.md]]

## 1. Qué es
Operación entre vectores que permite medir ángulos y detectar perpendicularidad.

## 2. Cómo reconocerlo
- Piden ángulo entre vectores, rectas o planos.
- Piden condición de perpendicularidad.
- Aparece \(\vec u\cdot\vec v\).

## 3. Árbol de decisión
¿Piden ángulo?
├─ Sí → usar producto escalar y normas.
└─ No → mirar si piden perpendicularidad.

¿Piden perpendicularidad?
├─ Sí → verificar \(\vec u\cdot\vec v=0\).
└─ No → puede ser herramienta para recta/plano.

## 4. Procedimiento típico
Extraer vectores → calcular \(\vec u\cdot\vec v\) → usar:
\[
\cos\theta=\frac{\vec u\cdot\vec v}{\|\vec u\|\|\vec v\|}
\]
Perpendicularidad:
\[
\vec u\perp\vec v \Leftrightarrow \vec u\cdot\vec v=0
\]

## 5. Trampas frecuentes
- No usar producto escalar con puntos: primero formar vectores.
- Para planos, el ángulo se trabaja con normales.
- Para recta-plano, intervienen director de recta y normal del plano.

## 6. Ejemplo mínimo
La fuente pide encontrar vectores perpendiculares a \(\vec u=(1,2,3)\) y \(\vec v=(0,2,5)\) usando condición de perpendicularidad.

## 7. Mini machete
Ángulo: coseno. Perpendicularidad: producto escalar cero.
