---
title: "Plano que contiene dos rectas - machete"
unidad: "Unidad 1"
tema: "Plano que contiene dos rectas"
fuente: "[[10_Unidad_1_Vectores_Recta_Plano/08_Recta_y_plano.md]]"
estado: machete_revisado
ultima_revision: 2026-05-09
prioridad: "Muy alta"
clasificacion: "Seguro entra"
---

# Plano que contiene dos rectas

Fuente original: [[10_Unidad_1_Vectores_Recta_Plano/08_Recta_y_plano.md]]

## 1. Qué es
Plano \(\pi\) que contiene dos rectas dadas.
La fuente separa los casos: rectas concurrentes, paralelas o alabeadas.

## 2. Cómo reconocerlo
- Enunciado: “hallar el plano que contiene a \(r_1\) y \(r_2\)”.
- Te dan dos rectas en \(\mathbb R^3\).
- Primero hay que decidir si se cortan, son paralelas o alabeadas.

## 3. Árbol de decisión
¿Las rectas se cortan?
├─ Sí → usar \(\vec v_1\) y \(\vec v_2\); normal \(\vec n=\vec v_1\times\vec v_2\).
└─ No → mirar si son paralelas.

¿Son paralelas?
├─ Sí → usar \(\vec v\) y \(\overrightarrow{P_1P_2}\); normal \(\vec n=\vec v\times\overrightarrow{P_1P_2}\).
└─ No → son alabeadas: no existe plano que contenga ambas.

## 4. Procedimiento típico
Clasificar rectas → elegir un punto de una recta → hallar normal → armar \(a(x-x_0)+b(y-y_0)+c(z-z_0)=0\).

## 5. Trampas frecuentes
- No todo par de rectas determina plano: si son alabeadas, no hay plano común.
- Si son paralelas, no alcanza el vector director: necesitás un vector entre puntos de rectas distintas.
- Si se cortan, el punto del plano puede ser el punto de intersección.

## 6. Ejemplo mínimo
La fuente indica para rectas paralelas: para hallar el vector normal, considerar uno de los vectores directores y un vector \(\overrightarrow{P_1P_2}\) determinado por un punto de cada recta.

## 7. Mini machete
Concurrentes: \(\vec n=\vec v_1\times\vec v_2\). Paralelas: \(\vec n=\vec v\times\overrightarrow{P_1P_2}\). Alabeadas: no hay plano.
