---
title: "Conjunto generador - machete"
unidad: "Unidad 3"
tema: "Conjunto generador"
fuente: "[[30_Unidad_3_Espacios_Vectoriales/02_Conjunto_generador_LI_LD_base_y_dimension.md]]"
estado: machete_revisado
ultima_revision: 2026-05-09
prioridad: "Alta"
clasificacion: "Seguro entra"
---

# Conjunto generador

Fuente original: [[30_Unidad_3_Espacios_Vectoriales/02_Conjunto_generador_LI_LD_base_y_dimension.md]]

## 1. Qué es
\(\{v_1,\dots,v_r\}\) genera \(V\) si todo vector de \(V\) puede escribirse como combinación lineal de esos vectores.

## 2. Cómo reconocerlo
- “Determinar si genera \(\mathbb R^n\)”.
- “Hallar el subespacio generado”.
- “¿Qué vectores pueden expresarse como combinación lineal de...?”

## 3. Árbol de decisión
¿Piden generar todo \(V\)?
├─ Sí → plantear vector genérico de \(V\) como combinación lineal.
└─ No → describir todas las combinaciones lineales.

¿El sistema para los escalares es compatible para todo vector genérico?
├─ Sí → genera.
└─ No → no genera todo el espacio.

## 4. Procedimiento típico
\[
(x_1,\dots,x_n)=\alpha_1v_1+\cdots+\alpha_rv_r
\]
→ armar sistema → analizar compatibilidad → concluir.

## 5. Trampas frecuentes
- Generar no exige independencia lineal.
- Puede generar con vectores de más.
- Si aparece parámetro, separar casos compatibles/incompatibles.

## 6. Ejemplo mínimo
La fuente prueba generador de \(\mathbb R^2\) planteando:
\[
(x,y)=\alpha(1,1)+\beta(1,-1)
\]
y obtiene solución para cualquier \((x,y)\).

## 7. Mini machete
Genera si podés fabricar cualquier vector del espacio.
