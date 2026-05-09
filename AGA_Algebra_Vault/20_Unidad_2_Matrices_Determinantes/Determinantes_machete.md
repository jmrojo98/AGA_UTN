---
title: "Determinantes - machete"
unidad: "Unidad 2"
tema: "Determinantes"
fuente: "[[20_Unidad_2_Matrices_Determinantes/02_Determinante_de_una_matriz.md]]"
estado: machete_revisado
ultima_revision: 2026-05-09
prioridad: "Muy alta"
clasificacion: "Seguro entra"
---

# Determinantes

Fuente original: [[20_Unidad_2_Matrices_Determinantes/02_Determinante_de_una_matriz.md]]

## 1. Qué es
Número real asociado a una matriz cuadrada.
Se anota \(\det(A)\) o \(|A|\). No existe para matrices rectangulares.

## 2. Cómo reconocerlo
- Piden calcular \(\det(A)\), \(|A|\) o decidir si \(A\) es inversible.
- Matriz cuadrada con filas/columnas especiales: ceros, iguales, proporcionales.
- Sistema cuadrado \(AX=B\): el determinante ayuda a clasificar.

## 3. Árbol de decisión
¿La matriz es cuadrada?
├─ No → no hay determinante.
└─ Sí → mirar orden y estructura.

¿Qué método conviene?
├─ \(2\times2\) → \(ad-bc\).
├─ \(3\times3\) → Sarrus o cofactores.
├─ Triangular → producto de diagonal.
└─ Muchos ceros → cofactores por fila/columna con más ceros.

¿Aparecen filas/columnas dependientes?
├─ Cero / iguales / proporcionales → determinante \(0\).
└─ No → aplicar propiedades o desarrollar.

## 4. Procedimiento típico
1. Chequear que sea cuadrada.
2. Buscar atajo: triangular, ceros, filas/columnas iguales o proporcionales.
3. Si no hay atajo, elegir Sarrus \(3\times3\) o cofactores.
4. Usar el resultado:
   - \(\det(A)\ne0\) → \(A\) inversible.
   - \(\det(A)=0\) → no inversible; en sistemas hay que analizar.

## 5. Trampas frecuentes
- Sarrus solo sirve para matrices \(3\times3\).
- \(\det(A+B)\ne\det(A)+\det(B)\) en general.
- Si permutás dos filas/columnas, cambia el signo.
- Si multiplicás una fila/columna por \(k\), el determinante queda multiplicado por \(k\).
- Si sumás a una fila/columna un múltiplo de otra, el determinante no cambia.

## 6. Ejemplo mínimo
Fuente \(2\times2\):
\[
\left|\begin{array}{cc}
a&b\\
c&d
\end{array}\right|=ad-bc
\]

Fuente triangular:
\[
A\in\mathbb R^{n\times n}\text{ triangular}\Rightarrow
\det(A)=a_{11}a_{22}\cdots a_{nn}
\]

Fuente cofactor:
\[
C_{ij}=(-1)^{i+j}\det(M_{ij})
\]

## 7. Mini machete
Primero buscá ceros/igualdad/proporcionalidad; después recién calculá.
