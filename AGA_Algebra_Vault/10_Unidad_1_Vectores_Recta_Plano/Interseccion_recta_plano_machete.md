---
title: "Intersección recta-plano - machete"
unidad: "Unidad 1"
tema: "Intersección recta-plano"
fuente: "[[10_Unidad_1_Vectores_Recta_Plano/08_Recta_y_plano.md]]"
estado: machete_revisado
ultima_revision: 2026-05-09
prioridad: "Muy alta"
clasificacion: "Seguro entra"
---

# Intersección recta-plano

Fuente original: [[10_Unidad_1_Vectores_Recta_Plano/08_Recta_y_plano.md]]

## 1. Qué es
Cruce entre una recta \(r\) y un plano \(\pi\).
Puede dar un punto, toda la recta o ningún punto.

## 2. Cómo reconocerlo
- Te dan \(r\) paramétrica/vectorial y \(\pi: ax+by+cz+d=0\).
- Piden \(r\cap\pi\).
- Piden decidir si la recta corta, está incluida o es paralela al plano.

## 3. Árbol de decisión
¿Tenés recta en paramétricas?
├─ Sí → reemplazar \(x,y,z\) en la ecuación del plano.
└─ No → pasar primero la recta a paramétricas.

¿Qué queda al reemplazar?
├─ \(\lambda = k\) → un punto: reemplazar \(k\) en la recta.
├─ \(0=0\) → \(r\subset\pi\), intersección \(r\).
└─ \(0=c,\ c\ne0\) → \(r\parallel\pi\), intersección \(\emptyset\).

## 4. Procedimiento típico
Recta → paramétricas → reemplazar en plano → resolver parámetro → interpretar.

## 5. Trampas frecuentes
- Si da \(0=0\), no es “infinitas soluciones sueltas”: la recta completa está en el plano.
- Si da absurdo, no busques punto: no hay intersección.
- Si sale parámetro, falta volver a reemplazarlo en \(x,y,z\).

## 6. Ejemplo mínimo
Fuente: para \(\pi:2x-3y+z+1=0\) y
\[
{r_1}:(x,y,z)=(0,1,3)+\alpha(1,0,1)
\]
se reemplaza en el plano:
\[
2\alpha-3\cdot1+(3+\alpha)+1=0\Rightarrow \alpha=-\frac13
\]
entonces
\[
r_1\cap\pi=\left\{\left(-\frac13,1,\frac83\right)\right\}.
\]

## 7. Mini machete
Reemplazar recta en plano: parámetro → punto; \(0=0\) → incluida; absurdo → paralela.
