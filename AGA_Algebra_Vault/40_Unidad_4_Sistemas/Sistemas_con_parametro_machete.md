---
title: "Sistemas con parámetro - machete"
unidad: "Unidad 4"
tema: "Sistemas con parámetro"
fuente: "[[40_Unidad_4_Sistemas/01_Rango_y_sistemas_de_ecuaciones_lineales.md]], [[40_Unidad_4_Sistemas/02_Relaciones_entre_soluciones_de_AX_B_y_AX_0_variables_libres.md]]"
estado: machete_revisado
ultima_revision: 2026-05-09
prioridad: "Muy alta"
clasificacion: "Seguro entra"
---

# Sistemas con parámetro

Fuente original: [[40_Unidad_4_Sistemas/01_Rango_y_sistemas_de_ecuaciones_lineales.md]], [[40_Unidad_4_Sistemas/02_Relaciones_entre_soluciones_de_AX_B_y_AX_0_variables_libres.md]]

## 1. Qué es
Sistema donde coeficientes o términos independientes dependen de un parámetro.
Se buscan valores que cambian rango, compatibilidad o cantidad de soluciones.

## 2. Cómo reconocerlo
- “Para qué valores de \(h\), \(k\), \(\lambda\)...”
- Piden SCD, SCI o SI según parámetro.
- Piden dimensión del homogéneo asociado.

## 3. Árbol de decisión
¿El parámetro afecta \(A\)?
├─ Sí → analizar \(rg(A)\).
└─ Si afecta \(B\) → analizar \(rg(A')\).

¿\(rg(A)=rg(A')\)?
├─ No → SI.
└─ Sí → compatible; mirar si \(rg(A)=n\).

## 4. Procedimiento típico
Escalonar con parámetro → detectar valores críticos → separar casos → comparar rangos → contar variables libres.

## 5. Trampas frecuentes
- No dividir por expresiones con parámetro sin separar el caso en que valen cero.
- Los valores críticos se analizan aparte.
- Compatible no significa siempre SCD.

## 6. Ejemplo mínimo
La fuente propone analizar rango de \(A\) según \(h\) y luego hallar valores de \(k\) para compatibilidad.

## 7. Mini machete
Parámetro = separar casos antes de concluir.
