---
title: "Paralelismo y perpendicularidad básica de rectas-planos - machete"
unidad: "Unidad 1"
tema: "Paralelismo y perpendicularidad básica de rectas/planos"
fuente: "[[10_Unidad_1_Vectores_Recta_Plano/05_Angulos_y_distancias.md]], [[10_Unidad_1_Vectores_Recta_Plano/08_Recta_y_plano.md]]"
estado: machete_revisado
ultima_revision: 2026-05-09
prioridad: "Alta"
clasificacion: "Seguro entra"
---

# Paralelismo y perpendicularidad básica de rectas/planos

Fuente original: [[10_Unidad_1_Vectores_Recta_Plano/05_Angulos_y_distancias.md]], [[10_Unidad_1_Vectores_Recta_Plano/08_Recta_y_plano.md]]

## 1. Qué es
Criterios vectoriales para comparar rectas y planos usando vectores directores y normales.

## 2. Cómo reconocerlo
- “Determinar si \(r\parallel\pi\)” o “\(r\perp\pi\)”.
- “Planos paralelos/perpendiculares”.
- “Hallar parámetro para que sean paralelos/perpendiculares”.

## 3. Árbol de decisión
Recta \(r\) y plano \(\pi\): ¿tenés director \(\vec v\) y normal \(\vec n\)?
├─ \(r\parallel\pi\) → verificar \(\vec v\cdot\vec n=0\).
└─ \(r\perp\pi\) → verificar \(\vec v\) paralelo a \(\vec n\).

Dos planos: ¿tenés normales \(\vec n_1,\vec n_2\)?
├─ Paralelos → normales paralelas.
└─ Perpendiculares → \(\vec n_1\cdot\vec n_2=0\).

## 4. Procedimiento típico
Extraer vectores → plantear condición → resolver parámetro si aparece → verificar si además hay intersección.

## 5. Trampas frecuentes
- Recta paralela al plano no significa necesariamente incluida.
- Para planos, comparás normales; para rectas, directores.
- Si hay parámetro, no alcanza “mirar”: hay que plantear ecuación vectorial o producto escalar.

## 6. Ejemplo mínimo
Fuente recta-plano: para anticipar \(r\parallel\pi\), se compara el vector normal del plano con el vector director de la recta.

## 7. Mini machete
Recta // plano: \(\vec v\cdot\vec n=0\). Recta ⟂ plano: \(\vec v\parallel\vec n\).
