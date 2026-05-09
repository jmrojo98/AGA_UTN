---
title: "Suma directa - machete"
unidad: "Unidad 3"
tema: "Suma directa"
fuente: "[[30_Unidad_3_Espacios_Vectoriales/03_Operaciones_con_subespacios.md]]"
estado: machete_revisado
ultima_revision: 2026-05-09
prioridad: "Alta"
clasificacion: "Seguro entra"
---

# Suma directa

Fuente original: [[30_Unidad_3_Espacios_Vectoriales/03_Operaciones_con_subespacios.md]]

## 1. Qué es
La suma \(S+T\) es directa si cada vector de la suma se escribe de manera única como \(s+t\).
En práctica: \(S\cap T=\{0\}\).

## 2. Cómo reconocerlo
- Piden decidir si \(S+T\) es suma directa.
- Aparece \(S\oplus T\).
- Piden descomposición única.

## 3. Árbol de decisión
¿Podés calcular \(S\cap T\)?
├─ Sí → hacerlo.
└─ No → usar dimensiones si están dadas.

¿\(S\cap T=\{0\}\)?
├─ Sí → suma directa.
└─ No → no es directa.

## 4. Procedimiento típico
Calcular intersección → revisar si solo contiene cero → concluir \(S\oplus T\) o no.

## 5. Trampas frecuentes
- Suma directa no significa “suma de dimensiones” sin condición.
- Si comparten una recta no nula, no es directa.
- Dos planos que se cortan en una recta no dan suma directa.

## 6. Ejemplo mínimo
La fuente muestra casos en \(\mathbb R^3\): dos rectas, dos planos que se cortan, plano y recta incluida/no incluida.

## 7. Mini machete
Suma directa ⇔ intersección trivial.
