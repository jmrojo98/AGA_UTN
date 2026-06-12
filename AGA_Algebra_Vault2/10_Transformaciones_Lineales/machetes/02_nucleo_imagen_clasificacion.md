---
title: Nucleo, imagen y clasificacion
unidad: Transformaciones lineales
tipo: machete
fuente: https://aga.frba.utn.edu.ar/nucleo-e-imagen-clasificacion-de-las-transformaciones-lineales/
estado: pendiente_revision
ultima_revision: 2026-06-06
---

# Nucleo, imagen y clasificacion

## Nucleo

Para hallar \(Nu(T)\):

1. Tomar vector generico del dominio.
2. Calcular \(T(v)\).
3. Igualar a cero:

\[
T(v)=0
\]

4. Resolver el sistema.
5. Escribir la solucion como generador.
6. Dar base y dimension.

Clave:

\[
Nu(T)=\{v \in V \mid T(v)=0_W\}
\]

Vive en el dominio.

## Imagen

Para hallar \(Im(T)\):

### Opcion A: separar variables

Si:

\[
T(x,y,z)=xw_1+yw_2+zw_3
\]

entonces:

\[
Im(T)=gen\{w_1,w_2,w_3\}
\]

Despues hay que sacar los dependientes para obtener una base.

### Opcion B: transformar una base

Si \(B=\{v_1,\ldots,v_n\}\) es base del dominio:

\[
\{T(v_1),\ldots,T(v_n)\}
\]

genera la imagen.

Eliminar:

- el vector cero;
- vectores repetidos;
- vectores dependientes.

Clave: genera imagen no significa automaticamente base.

## Teorema de dimensiones

\[
dim(V)=dim(Nu(T))+dim(Im(T))
\]

Usos:

- controlar resultados;
- encontrar una dimension faltante;
- decidir sobreyectividad si ya se sabe la dimension de la imagen.

## Clasificacion rapida

| Tipo | Nombre | Criterio |
|---|---|---|
| Inyectiva | Monomorfismo | \(Nu(T)=\{0\}\) |
| Sobreyectiva | Epimorfismo | \(Im(T)=W\) |
| Biyectiva | Isomorfismo | nucleo trivial e imagen igual al codominio |

## Caso \(dim(V)=dim(W)\)

Si dominio y codominio tienen la misma dimension finita:

\[
inyectiva \Leftrightarrow sobreyectiva \Leftrightarrow biyectiva
\]

Entonces alcanza con probar una:

- \(Nu(T)=\{0\}\);
- \(dim(Im(T))=dim(W)\);
- determinante no nulo, si hay matriz cuadrada asociada.

## Errores que cuestan puntos

- Si una variable no aparece, queda libre; no vale cero.
- El nucleo no esta en el codominio: esta en el dominio.
- La imagen no esta en el dominio: esta en el codominio.
- No llamar base a un conjunto generador sin chequear LI.
- No usar \(dim(W)\) en el lado izquierdo del teorema de dimensiones: va \(dim(V)\).

## Frases utiles

"El nucleo se obtiene igualando la transformacion al vector nulo del codominio."

"La imagen queda generada por los vectores que acompanan a los parametros de la formula."

"Como los transformados de una base del dominio generan la imagen, aplicamos \(T\) a la base canonica y depuramos los vectores dependientes."

"Como el nucleo es trivial, la transformacion es inyectiva."

"Como la imagen tiene la misma dimension que el codominio, la transformacion es sobreyectiva."

## Ver tambien

- [[10_Transformaciones_Lineales/02_Nucleo_imagen_y_clasificacion]]
- [[10_Transformaciones_Lineales/01_Definicion_y_propiedades_de_transformaciones_lineales]]
