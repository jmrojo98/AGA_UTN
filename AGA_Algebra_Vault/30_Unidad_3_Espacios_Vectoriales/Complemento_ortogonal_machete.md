---
title: "Complemento ortogonal - machete"
unidad: "Unidad 3"
tema: "Complemento ortogonal"
fuente: "[[30_Unidad_3_Espacios_Vectoriales/03_Operaciones_con_subespacios.md]]"
estado: machete_revisado
ultima_revision: 2026-05-09
prioridad: "Muy alta"
clasificacion: "Seguro entra"
---

# Complemento ortogonal

Fuente original: [[30_Unidad_3_Espacios_Vectoriales/03_Operaciones_con_subespacios.md]]

## 1. Qué es
Conjunto de vectores ortogonales a todos los vectores de un subespacio.
Se trabaja usando producto interno.

## 2. Cómo reconocerlo
- Piden \(S^\perp\).
- Dan generadores de \(S\) o ecuaciones.
- Aparece “ortogonal a todo vector de \(S\)”.

## 3. Árbol de decisión
¿Tenés generadores de \(S\)?
├─ Sí → imponer producto interno cero con cada generador.
└─ No → buscar una base/generadores de \(S\).

¿Piden base de \(S^\perp\)?
├─ Sí → resolver sistema homogéneo y parametrizar.
└─ No → describir condiciones.

## 4. Procedimiento típico
Tomar \(x\) genérico → plantear \(x\cdot v_i=0\) para cada generador \(v_i\) → resolver → extraer base.

## 5. Trampas frecuentes
- No alcanza ser ortogonal a un vector si el subespacio tiene varios generadores.
- Conviene usar una base de \(S\), no todos los generadores redundantes.
- \(S^\perp\) también es subespacio.

## 6. Ejemplo mínimo
La fuente calcula complementos ortogonales planteando producto interno nulo contra los generadores del subespacio.

## 7. Mini machete
Complemento ortogonal = resolver productos escalares igual a cero.
