---
title: "Propiedades de determinantes - machete"
unidad: "Unidad 2"
tema: "Propiedades de determinantes"
fuente: "[[20_Unidad_2_Matrices_Determinantes/02_Determinante_de_una_matriz.md]]"
estado: machete_revisado
ultima_revision: 2026-05-09
prioridad: "Muy alta"
clasificacion: "Seguro entra"
---

# Propiedades de determinantes

Fuente original: [[20_Unidad_2_Matrices_Determinantes/02_Determinante_de_una_matriz.md]]

## 1. Qué es
Reglas que permiten calcular o simplificar determinantes sin desarrollar todo por cofactores.

## 2. Cómo reconocerlo
- Enunciados de verdadero/falso.
- Matrices con filas/columnas iguales, proporcionales o con ceros.
- Operaciones elementales sobre filas/columnas.

## 3. Árbol de decisión
¿Hay fila/columna cero, igual o proporcional?
├─ Sí → determinante \(0\).
└─ No → mirar operaciones.

¿Se permutan filas/columnas?
├─ Sí → cambia el signo.
└─ No → si se suma múltiplo de otra, no cambia.

## 4. Procedimiento típico
Buscar atajos → aplicar propiedad → reducir a matriz triangular o más simple → calcular.

## 5. Trampas frecuentes
- Multiplicar una columna por \(k\) multiplica el determinante por \(k\).
- Permutar dos columnas cambia signo, no valor absoluto.
- Sumar múltiplo de otra columna no cambia el determinante.
- \(\det(AB)=\det(A)\det(B)\).

## 6. Ejemplo mínimo
Fuente: si a una columna se le suma un múltiplo de otra, el determinante no varía.

## 7. Mini machete
Ceros/proporcionales matan; permutar cambia signo; sumar múltiplo conserva.
