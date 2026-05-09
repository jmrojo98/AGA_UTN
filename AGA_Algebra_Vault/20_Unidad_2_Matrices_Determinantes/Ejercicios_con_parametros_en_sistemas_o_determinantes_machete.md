---
title: "Ejercicios con parámetros en sistemas o determinantes - machete"
unidad: "Unidad 2 / Unidad 4"
tema: "Ejercicios con parámetros en sistemas o determinantes"
fuente: "[[20_Unidad_2_Matrices_Determinantes/03_Matrices_y_sistemas_de_ecuaciones_lineales.md]], [[20_Unidad_2_Matrices_Determinantes/02_Determinante_de_una_matriz.md]]"
estado: machete_revisado
ultima_revision: 2026-05-09
prioridad: "Alta"
clasificacion: "Probablemente entra"
---

# Ejercicios con parámetros en sistemas o determinantes

Fuente original: [[20_Unidad_2_Matrices_Determinantes/03_Matrices_y_sistemas_de_ecuaciones_lineales.md]], [[20_Unidad_2_Matrices_Determinantes/02_Determinante_de_una_matriz.md]]

## 1. Qué es
Ejercicios donde una matriz o sistema depende de \(k\), \(a\), \(\lambda\), etc.
Se buscan valores que cambian inversibilidad o tipo de sistema.

## 2. Cómo reconocerlo
- “Para qué valores de \(k\)...”
- “Determinar si admite infinitas soluciones”.
- Determinante con parámetro.

## 3. Árbol de decisión
¿El sistema es cuadrado?
├─ Sí → calcular \(\det(A)\) en función del parámetro.
└─ No → usar rango/Gauss.

¿\(\det(A)=0\)?
├─ No → SCD / matriz inversible.
└─ Sí → analizar aparte esos valores.

## 4. Procedimiento típico
Calcular determinante → resolver \(\det(A)=0\) → separar casos → para casos críticos usar Gauss/rango o condición del enunciado.

## 5. Trampas frecuentes
- No terminar en \(\det(A)=0\): esos valores requieren análisis.
- Si es homogéneo y \(\det(A)=0\), la fuente marca SCI.
- Si no es homogéneo, \(\det(A)=0\) no decide solo.

## 6. Ejemplo mínimo
Fuente:
\[
\det(A)=-3k^2+9k-6=0\Leftrightarrow k=1\vee k=2
\]
Para el sistema homogéneo, admite infinitas soluciones para esos valores.

## 7. Mini machete
Parámetro: primero valores críticos con \(\det=0\), después clasificar caso por caso.
