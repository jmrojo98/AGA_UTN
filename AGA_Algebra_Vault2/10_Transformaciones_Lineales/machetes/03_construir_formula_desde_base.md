---
title: Construir formula desde imagenes de una base
unidad: Transformaciones lineales
tipo: machete
fuente: https://aga.frba.utn.edu.ar/teorema-fundamental-de-las-transformaciones-lineales/
estado: pendiente_revision
ultima_revision: 2026-06-06
---

# Construir formula desde imagenes de una base

## Cuando usarlo

Cuando el ejercicio da datos como:

\[
T(v_1)=w_1,\quad T(v_2)=w_2,\quad \ldots
\]

y pide hallar la formula de \(T\), o decidir si existe y es unica.

## Paso 1: verificar la base

Mirar los vectores del dominio:

\[
v_1,\ldots,v_n
\]

Si forman una base del dominio, entonces existe una unica TL que cumple los datos.

Si no forman base, ir a la seccion "si no es base".

## Paso 2: escribir el vector generico

Para dominio \(\mathbb{R}^2\):

\[
(x,y)=\alpha v_1+\beta v_2
\]

Para dominio \(\mathbb{R}^3\):

\[
(x,y,z)=\alpha v_1+\beta v_2+\gamma v_3
\]

Resolver \(\alpha,\beta,\gamma\) en funcion de \(x,y,z\).

## Paso 3: aplicar linealidad

Si:

\[
v=\alpha v_1+\beta v_2
\]

entonces:

\[
T(v)=\alpha T(v_1)+\beta T(v_2)
\]

Reemplazar los transformados dados.

## Paso 4: simplificar

Desarrollar y dejar la formula:

\[
T(x,y)=...
\]

o

\[
T(x,y,z)=...
\]

## Si no es base

### Si los vectores dados son LD

Buscar relaciones lineales.

Ejemplo:

\[
v_3=v_1-v_2
\]

Entonces debe cumplirse:

\[
T(v_3)=T(v_1)-T(v_2)
\]

### Resultado

| Lo que pasa | Conclusion |
|---|---|
| Forman base | Existe y es unica |
| No forman base y no respetan relaciones | No existe |
| No forman base pero respetan relaciones | Existe, pero no es unica |

## Trucos geometricos

### Reflexion respecto de una recta

Elegir:

- un vector sobre la recta: queda igual;
- un vector perpendicular: cambia de signo.

### Reflexion respecto de un plano

Elegir:

- dos vectores LI dentro del plano: quedan iguales;
- un vector normal al plano: cambia de signo.

## Errores frecuentes

- No verificar que los vectores iniciales sean base.
- Calcular mal las coordenadas en la base.
- Usar la base canonica cuando la base conveniente es otra.
- Confundir "los datos son consistentes" con "la TL queda determinada".
- Olvidar que una TL no puede trasladar el origen.

## Frase de parcial

"Como los vectores dados forman una base del dominio, por el teorema fundamental existe una unica transformacion lineal que toma esos valores. Escribimos un vector generico en esa base y aplicamos linealidad."

## Ver tambien

- [[10_Transformaciones_Lineales/03_Teorema_fundamental_de_transformaciones_lineales]]
- [[10_Transformaciones_Lineales/02_Nucleo_imagen_y_clasificacion]]
