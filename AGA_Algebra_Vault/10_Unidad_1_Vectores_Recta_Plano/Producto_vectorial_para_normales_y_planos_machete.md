---
title: "Producto vectorial para normales y planos - machete"
unidad: "Unidad 1"
tema: "Producto vectorial para normales y planos"
fuente: "[[10_Unidad_1_Vectores_Recta_Plano/03_Producto_vectorial_y_mixto.md]]"
estado: machete_revisado
ultima_revision: 2026-05-09
prioridad: "Alta"
clasificacion: "Seguro entra"
---

# Producto vectorial para normales y planos

Fuente original: [[10_Unidad_1_Vectores_Recta_Plano/03_Producto_vectorial_y_mixto.md]]

## 1. Qué es
El producto vectorial \(\vec u\times\vec v\) da un vector perpendicular a \(\vec u\) y a \(\vec v\).
Sirve para fabricar normales de planos.

## 2. Cómo reconocerlo
- Te dan dos direcciones de un plano.
- Te dan tres puntos y necesitás un plano.
- Te piden normal a dos vectores.

## 3. Árbol de decisión
¿Necesitás normal de un plano?
├─ Tenés dos vectores del plano → \(\vec n=\vec u\times\vec v\).
└─ Tenés tres puntos → formar dos vectores y cruzarlos.

¿Los vectores son paralelos?
├─ Sí → producto vectorial nulo: no determinan plano.
└─ No → el producto sirve como normal.

## 4. Procedimiento típico
Formar \(\vec u,\vec v\) → calcular \(\vec u\times\vec v\) → usarlo como \(\vec n=(a,b,c)\) → armar plano.

## 5. Trampas frecuentes
- Cambiar el orden cambia el sentido, pero para plano sirve cualquier normal no nula.
- Si \(\vec u\times\vec v=\vec0\), los vectores son paralelos.
- No confundir producto vectorial con producto escalar.

## 6. Ejemplo mínimo
Fuente: el producto vectorial de \(\vec u\) y \(\vec v\) es un vector con dirección perpendicular a ambos:
\[
\vec w\bot\vec u,\quad \vec w\bot\vec v
\]

## 7. Mini machete
Dos direcciones del plano → cruzarlas → normal del plano.
