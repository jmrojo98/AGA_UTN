---
title: Nucleo, imagen y clasificacion de transformaciones lineales
unidad: Transformaciones lineales
seccion: 2
tipo: teoria
fuente: https://aga.frba.utn.edu.ar/nucleo-e-imagen-clasificacion-de-las-transformaciones-lineales/
estado: pendiente_revision
ultima_revision: 2026-06-06
---

# Nucleo, imagen y clasificacion

## Idea central

Para estudiar una transformacion lineal no alcanza con saber su formula. Hay que entender dos subespacios asociados:

- el **nucleo**, que mide que vectores del dominio se anulan;
- la **imagen**, que mide que vectores del codominio se pueden alcanzar.

Con esas dos piezas se puede clasificar la transformacion como inyectiva, sobreyectiva o biyectiva.

## Nucleo

Sea \(F:V \to W\) una transformacion lineal. El nucleo es:

\[
Nu(F)=\{v \in V \mid F(v)=0_W\}
\]

Interpretacion:

- vive dentro del dominio \(V\);
- contiene todos los vectores que van al cero;
- siempre es subespacio de \(V\);
- si solo contiene al vector nulo, la TL es inyectiva.

## Imagen

La imagen es:

\[
Im(F)=\{w \in W \mid w=F(v),\ v \in V\}
\]

Interpretacion:

- vive dentro del codominio \(W\);
- contiene todos los vectores que efectivamente salen como resultado de aplicar \(F\);
- siempre es subespacio de \(W\);
- si coincide con todo \(W\), la TL es sobreyectiva.

## Como hallar el nucleo

Procedimiento:

1. Tomar un vector generico del dominio.
2. Aplicar la transformacion.
3. Igualar el resultado al vector nulo del codominio.
4. Resolver el sistema.
5. Escribir las soluciones como conjunto generado.
6. Extraer una base y dimension.

Ejemplo de forma:

\[
T(x,y,z)=(x-2y,0,2x-4y)
\]

Para hallar \(Nu(T)\):

\[
(x-2y,0,2x-4y)=(0,0,0)
\]

Esto da la condicion \(x=2y\). La variable \(z\) queda libre porque no aparece restringida.

Entonces los vectores del nucleo tienen forma:

\[
(2y,y,z)=y(2,1,0)+z(0,0,1)
\]

Por lo tanto:

\[
Nu(T)=gen\{(2,1,0),(0,0,1)\}
\]

y una base posible es:

\[
B_{Nu}=\{(2,1,0),(0,0,1)\}
\]

## Como hallar la imagen

Hay dos metodos utiles.

### Metodo 1: separar variables en la formula

Si:

\[
T(x,y,z)=(x-2y,0,2x-4y)
\]

se separa por variables:

\[
T(x,y,z)=x(1,0,2)+y(-2,0,-4)+z(0,0,0)
\]

Los vectores obtenidos generan la imagen:

\[
Im(T)=gen\{(1,0,2),(-2,0,-4)\}
\]

Como \((-2,0,-4)=-2(1,0,2)\), sobra uno. Una base posible es:

\[
B_{Im}=\{(1,0,2)\}
\]

### Metodo 2: transformar una base del dominio

Si \(B=\{v_1,\ldots,v_n\}\) es base de \(V\), entonces:

\[
\{F(v_1),\ldots,F(v_n)\}
\]

genera \(Im(F)\).

Importante: esos transformados generan la imagen, pero no necesariamente son base. Pueden ser linealmente dependientes o incluir el vector cero.

Procedimiento:

1. Elegir una base del dominio, normalmente la canonica.
2. Aplicar \(F\) a cada vector de la base.
3. Eliminar vectores nulos y dependientes.
4. Lo que queda como LI es una base de la imagen.

## Teorema de las dimensiones

Si \(F:V \to W\) es TL y \(dim(V)\) es finita, entonces:

\[
dim(V)=dim(Nu(F))+dim(Im(F))
\]

Lectura para ejercicios:

- si conozco nucleo, puedo calcular dimension de imagen;
- si conozco imagen, puedo calcular dimension de nucleo;
- sirve como control de coherencia;
- no reemplaza siempre el calculo de una base, pero ayuda a saber que dimension deberia tener.

Ejemplo:

Si \(T:\mathbb{R}^3 \to \mathbb{R}^2\) y \(dim(Nu(T))=1\), entonces:

\[
3=1+dim(Im(T))
\]

\[
dim(Im(T))=2
\]

Como la imagen esta dentro de \(\mathbb{R}^2\) y tiene dimension 2, entonces:

\[
Im(T)=\mathbb{R}^2
\]

## Clasificacion

### Monomorfismo

Una TL es monomorfismo si es inyectiva.

Criterio practico:

\[
F \text{ es inyectiva} \Leftrightarrow Nu(F)=\{0_V\}
\]

En ejercicios: hallar el nucleo. Si no hay variables libres y solo queda la solucion nula, es monomorfismo.

### Epimorfismo

Una TL es epimorfismo si es sobreyectiva.

Criterio practico:

\[
F \text{ es sobreyectiva} \Leftrightarrow Im(F)=W
\]

En ejercicios: hallar la dimension de la imagen y compararla con la dimension del codominio. Si coinciden, la imagen es todo el codominio.

### Isomorfismo

Una TL es isomorfismo si es biyectiva.

Criterio practico:

\[
F \text{ es isomorfismo}
\Leftrightarrow
Nu(F)=\{0_V\}
\text{ e }
Im(F)=W
\]

Es decir: debe ser monomorfismo y epimorfismo a la vez.

## Caso especial: dominio y codominio con igual dimension

Si:

\[
F:V \to W
\]

y

\[
dim(V)=dim(W)=n
\]

entonces:

\[
F \text{ inyectiva}
\Leftrightarrow
F \text{ sobreyectiva}
\Leftrightarrow
F \text{ biyectiva}
\]

Esto es muy util en ejercicios con \(F:\mathbb{R}^n \to \mathbb{R}^n\). Basta probar una de las dos cosas:

- nucleo trivial;
- imagen de dimension \(n\);
- matriz asociada con determinante no nulo, cuando corresponda.

## Ejercicio con parametro

Si una TL va de \(\mathbb{R}^3\) a \(\mathbb{R}^3\), para que sea biyectiva alcanza pedir que el nucleo sea trivial.

Eso suele llevar a un sistema homogeneo:

\[
A X = 0
\]

Para que el sistema tenga solo la solucion nula:

\[
\det(A) \neq 0
\]

En la fuente aparece un ejemplo donde la condicion queda:

\[
2k-3 \neq 0
\]

por lo tanto:

\[
k \neq \frac{3}{2}
\]

## Errores tipicos

- Pensar que si una variable "no aparece", entonces vale cero. En realidad queda libre.
- Confundir nucleo con imagen: el nucleo esta en el dominio; la imagen esta en el codominio.
- Dar generadores de la imagen y llamarlos base sin verificar LI.
- Usar el teorema de dimensiones con la dimension del codominio en lugar de la dimension del dominio.
- Creer que una TL inyectiva siempre es sobreyectiva. Eso solo vale automaticamente si dominio y codominio tienen la misma dimension finita.
- Olvidar que el vector cero nunca puede formar parte de una base.

## Checklist de estudio

- Puedo definir \(Nu(F)\) e \(Im(F)\).
- Puedo hallar el nucleo igualando \(F(v)=0\).
- Puedo hallar la imagen separando variables o transformando una base.
- Puedo usar \(dim(V)=dim(Nu)+dim(Im)\).
- Puedo decidir si una TL es mono, epi o iso.
- Puedo justificar el caso especial \(dim(V)=dim(W)\).

## Conexiones

- [[10_Transformaciones_Lineales/01_Definicion_y_propiedades_de_transformaciones_lineales|Definicion de TL]]: el nucleo y la imagen solo se estudian asi porque \(F\) es lineal.
- La regla "transformados de una base generan la imagen" prepara el [[10_Transformaciones_Lineales/00_Unidad_Transformaciones_Lineales|teorema fundamental de las TL]].
- El criterio de isomorfismo conecta con matriz asociada, determinantes e inversa.

## Fuente

- AGA FRBA: https://aga.frba.utn.edu.ar/nucleo-e-imagen-clasificacion-de-las-transformaciones-lineales/
