---
title: Teorema fundamental de las transformaciones lineales
unidad: Transformaciones lineales
seccion: 3
tipo: teoria
fuente: https://aga.frba.utn.edu.ar/teorema-fundamental-de-las-transformaciones-lineales/
estado: pendiente_revision
ultima_revision: 2026-06-06
---

# Teorema fundamental de las transformaciones lineales

## Idea central

Una transformacion lineal queda completamente determinada si se sabe que hace sobre una base del dominio.

Esto es clave para ejercicios donde no dan la formula de \(T\), sino datos del tipo:

\[
T(v_1)=w_1,\quad T(v_2)=w_2,\quad \ldots,\quad T(v_n)=w_n
\]

Si \(v_1,\ldots,v_n\) forman una base del dominio, entonces existe una unica transformacion lineal que cumple esas asignaciones.

## Enunciado

Sean \(V\) y \(W\) espacios vectoriales. Sea:

\[
B=\{v_1,v_2,\ldots,v_n\}
\]

una base de \(V\). Sean \(w_1,w_2,\ldots,w_n\) vectores cualesquiera de \(W\).

Entonces existe una unica transformacion lineal:

\[
T:V \to W
\]

tal que:

\[
T(v_1)=w_1,\quad T(v_2)=w_2,\quad \ldots,\quad T(v_n)=w_n
\]

## Por que importa

El teorema permite construir una TL sin conocer inicialmente su formula. La informacion sobre una base alcanza porque cualquier vector del dominio se escribe de manera unica como combinacion lineal de esa base.

Si:

\[
v=\alpha_1v_1+\cdots+\alpha_nv_n
\]

entonces por linealidad:

\[
T(v)=\alpha_1T(v_1)+\cdots+\alpha_nT(v_n)
\]

y como conocemos los \(T(v_i)\):

\[
T(v)=\alpha_1w_1+\cdots+\alpha_nw_n
\]

## Procedimiento para encontrar la formula

1. Verificar que los vectores del dominio dados forman una base.
2. Tomar un vector generico del dominio.
3. Escribirlo como combinacion lineal de esa base.
4. Resolver los coeficientes \(\alpha_i\) en funcion de las coordenadas genericas.
5. Aplicar \(T\) a la combinacion lineal.
6. Usar linealidad para reemplazar por los transformados dados.
7. Simplificar y obtener la formula de \(T\).

Ver tambien: [[10_Transformaciones_Lineales/machetes/03_construir_formula_desde_base|Machete - Construir formula desde imagenes de una base]].

## Ejemplo tipo: base no canonica en \(\mathbb{R}^2\)

Supongamos que:

\[
B=\{(1,0),(1,1)\}
\]

y que:

\[
T(1,0)=(0,1,0)
\]

\[
T(1,1)=(0,1,0)
\]

Como \(B\) es base de \(\mathbb{R}^2\), existe una unica TL que cumple eso.

Para hallar la formula, escribimos:

\[
(x,y)=\alpha(1,0)+\beta(1,1)
\]

Entonces:

\[
x=\alpha+\beta,\quad y=\beta
\]

\[
\alpha=x-y,\quad \beta=y
\]

Aplicamos \(T\):

\[
T(x,y)=T(\alpha(1,0)+\beta(1,1))
\]

\[
T(x,y)=\alpha T(1,0)+\beta T(1,1)
\]

\[
T(x,y)=(x-y)(0,1,0)+y(0,1,0)
\]

\[
T(x,y)=(0,x,0)
\]

## Interpretacion geometrica

Una TL siempre manda el vector cero al vector cero. Por eso una figura que contiene al origen no puede transformarse mediante una TL en una figura donde el origen ya no queda fijo.

Este criterio sirve para descartar transformaciones geometricas que parecen razonables pero no son lineales, por ejemplo traslaciones.

## Elegir una base conveniente

En ejercicios geometricos conviene elegir vectores que hagan facil saber su imagen.

### Simetria respecto de una recta en \(\mathbb{R}^2\)

Para una reflexion respecto de una recta:

- un vector sobre la recta queda igual;
- un vector perpendicular a la recta cambia de signo.

Por ejemplo, para la recta \(y=3x\), una base conveniente es:

\[
v=(1,3),\quad w=(-3,1)
\]

Entonces:

\[
T(v)=v
\]

\[
T(w)=-w
\]

Con esos datos se construye la formula escribiendo \((x,y)\) como combinacion lineal de \(v\) y \(w\).

### Reflexion respecto de un plano en \(\mathbb{R}^3\)

Para una reflexion respecto de un plano:

- dos vectores LI dentro del plano quedan iguales;
- un vector perpendicular al plano cambia de signo.

Para el plano \(x=y\), una eleccion conveniente es:

\[
v_1=(1,1,0),\quad v_2=(0,0,1),\quad v_3=(1,-1,0)
\]

Entonces:

\[
T(v_1)=v_1,\quad T(v_2)=v_2,\quad T(v_3)=-v_3
\]

Como esos tres vectores forman una base de \(\mathbb{R}^3\), la TL queda definida de forma unica.

## Cuando los vectores dados no forman base

El teorema fundamental se puede aplicar directamente solo si los vectores del dominio forman una base.

Si no forman base, hay que analizar consistencia.

### Caso 1: son LD y no conservan relaciones

Si un vector dado es combinacion lineal de otros, sus imagenes deben conservar esa misma combinacion.

Ejemplo conceptual:

\[
v_3=v_1-v_2
\]

Entonces necesariamente:

\[
T(v_3)=T(v_1)-T(v_2)
\]

Si los datos no cumplen esto, no existe una TL que satisfaga esas condiciones.

### Caso 2: son LD pero conservan relaciones

Si los datos conservan las relaciones lineales, puede existir una TL, pero no queda necesariamente determinada de forma unica.

Para que sea unica, falta completar la informacion hasta tener imagenes de una base del dominio.

## Tres resultados tipicos

Cuando te dan valores de \(T\) sobre algunos vectores del dominio:

| Situacion | Resultado |
|---|---|
| Los vectores dados forman base | Existe y es unica |
| Son LD y no se conservan las combinaciones lineales | No existe |
| Son LD y se conservan las combinaciones lineales | Existe, pero no es unica |

## Errores tipicos

- Aplicar el teorema sin verificar que los vectores del dominio sean base.
- Confundir "existe" con "existe y es unica".
- No revisar relaciones lineales cuando los vectores dados son LD.
- Escribir mal las coordenadas de \((x,y)\) o \((x,y,z)\) en la base dada.
- En ejercicios geometricos, elegir una base que no permite saber facilmente los transformados.
- Olvidar que las traslaciones no son TL porque no fijan el origen.

## Checklist de estudio

- Puedo enunciar que una TL queda determinada por sus valores sobre una base.
- Puedo hallar la formula usando coordenadas en una base no canonica.
- Puedo decidir si los datos dados determinan una TL unica.
- Puedo detectar cuando no existe TL por no conservar combinaciones lineales.
- Puedo elegir bases convenientes para reflexiones.

## Conexiones

- Depende de [[10_Transformaciones_Lineales/01_Definicion_y_propiedades_de_transformaciones_lineales|linealidad y conservacion de combinaciones lineales]].
- Usa bases y coordenadas, que despues conectan con [[10_Transformaciones_Lineales/00_Unidad_Transformaciones_Lineales|matriz asociada]] y cambio de base.
- Se relaciona con [[10_Transformaciones_Lineales/02_Nucleo_imagen_y_clasificacion|imagen]], porque los transformados de una base generan la imagen.

## Fuente

- AGA FRBA: https://aga.frba.utn.edu.ar/teorema-fundamental-de-las-transformaciones-lineales/
