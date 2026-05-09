---
title: "Base y dimensión - machete"
unidad: "Unidad 3"
tema: "Base y dimensión"
fuente: "[[30_Unidad_3_Espacios_Vectoriales/02_Conjunto_generador_LI_LD_base_y_dimension.md]]"
estado: machete_revisado
ultima_revision: 2026-05-09
prioridad: "Muy alta"
clasificacion: "Seguro entra"
---

# Base y dimensión

Fuente original: [[30_Unidad_3_Espacios_Vectoriales/02_Conjunto_generador_LI_LD_base_y_dimension.md]]

## 1. Qué es
Una base de \(V\) es un conjunto que genera \(V\) y es linealmente independiente.
La dimensión es la cantidad de vectores de una base.

## 2. Cómo reconocerlo
- “Decidir si es base”.
- “Hallar base y dimensión”.
- Te dan generadores o ecuaciones de un subespacio.

## 3. Árbol de decisión
¿El conjunto tiene \(\dim(V)\) vectores?
├─ Sí → alcanza probar LI o que genera.
└─ No → buscar base eliminando sobrantes o agregando faltantes.

¿Definen subespacio por ecuaciones?
├─ Sí → resolver sistema y parametrizar.
└─ No → si dan generadores, revisar LI/LD.

## 4. Procedimiento típico
Para base: probar LI + generador.
Para dimensión: encontrar una base y contar vectores.

## 5. Trampas frecuentes
- Base no es cualquier generador: también debe ser LI.
- Distintas bases de un mismo espacio tienen la misma cantidad de vectores.
- El espacio \(\{0_V\}\) no tiene base; se asigna dimensión \(0\).

## 6. Ejemplo mínimo
Fuente:
\[
B=\{v_1,\dots,v_n\}\text{ base de }V
\Rightarrow \dim(V)=n
\]

## 7. Mini machete
Base = genera + LI. Dimensión = cantidad de vectores de una base.
