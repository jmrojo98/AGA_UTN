---
title: Haz de planos
unidad: Unidad 1 - Vectores, recta y plano
tema: Haz de planos
fuente: AGA FRBA UTN
estado: fuente_original_convertida
ultima_revision: '2026-05-09'
url_original: https://aga.frba.utn.edu.ar/haz-de-planos/
fecha_extraccion: '2026-05-09'
---

# Haz de planos

Sean \({\pi \_1}\) y *\({\pi \_2}\)* dos planos [no paralelos](https://aga.frba.utn.edu.ar/angulos-y-distancias/#Planos_perpendiculares_y_planos_paralelos):

\[{\pi \_1}:\;\;{a\_1}\;x + {b\_1}\;y + {c\_1}\;z + {d\_1} = 0\]

\[{\pi \_2}:\;\;{a\_2}\;x + {b\_{2\;}}y + {c\_2}\;z + {d\_2} = 0\]

La intersección de dos planos no paralelos [es una recta](https://aga.frba.utn.edu.ar/recta-en-r3/#Recta_definida_como_interseccion_de_dos_planos). Se denomina **haz de planos** al conjunto de planos que pasan por dicha recta. Uno podría imaginarse al haz de planos como si fueran las hojas de un libro abierto:

![gif008-haz-de-planos](https://aga.frba.utn.edu.ar/wp-content/uploads/2016/09/GIF008-haz-de-planos.gif)

Puede demostrarse que la ecuación del haz de planos que pasan por la recta de intersección entre *\({\pi \_1}\;y\;\;{\pi \_2}\;\;\)*es la siguiente:

\[{k\_1}\left( {{a\_1}x + {b\_1}y + {c\_1}z + {d\_1}} \right) + {k\_2}\left( {{a\_2}x + {b\_2}y + {c\_2}z + {d\_2}} \right) = 0\;\;\;\;\;,\;\;\;{k\_1},{k\_2} \in \mathbb{R}\]

\[Haz\;de\;planos\;que\;pasan\;por\;la\;recta\;\;\;r = {\pi \_1} \cap {\pi \_2}\]

Para cada par de valores de *\({k\_1}\)* y *\({k\_2}\)* se obtiene un plano que pasa por la recta *\(r\)*.

Si *\({k\_1}\; = 0\)* y *\({k\_2} \ne 0\)*, se obtiene la ecuación del plano *\({\pi \_2}.\)*

Si *\({k\_2} = 0\)* y *\({k\_1} \ne 0\)*, se obtiene la ecuación del plano *\({\pi \_1}\)*.

Si suponemos que alguna de las constantes es diferente de cero, por ejemplo *\({k\_1} \ne 0\)* , podemos dividir la ecuación del haz por*\({k\_1}\)*:

\[\frac{{{k\_1}}}{{{k\_1}}}\left( {{a\_1}x + {b\_1}y + {c\_1}z + {d\_1}} \right) + \frac{{{k\_2}}}{{{k\_1}}}\left( {{a\_2}x + {b\_2}y + {c\_2}z + {d\_2}} \right) = 0\]

Y renombrando *\(\frac{{{k\_2}}}{{{k\_1}}} = k\)* queda:

\[\left( {{a\_1}x + {b\_1}y + {c\_1}z + {d\_1}} \right) + k\left( {{a\_2}x + {b\_2}y + {c\_2}z + {d\_2}} \right) = 0\]

Esta expresión se llama *haz reducido*. ¿De dónde proviene el nombre de «reducido»?

Falta *\({\pi \_2}\;\)* porque *\({\pi \_2}\)* se corresponde con *\({k\_1} = 0\)*. Por lo tanto, en el haz reducido están todos los planos que pasan por *\(r = {\pi \_1} \cap {\pi \_2}\)* excepto *\({\pi \_2}.\)*

###### Ejemplo

Dados los planos:

\[{\pi \_1}:\;x + 2y + 3z + 1 = 0\]

\[{\pi \_2}:\;\;3x – 5y + z + 10 = 0\]

Encontrar la ecuación de un plano que pase por la recta de intersección entre *\({\pi \_1}\)* y *\({\pi \_2}\)* y que:

a) Sea paralelo al eje *\(x\)*

b) Sea perpendicular al plano *\(x + y + z = 0\)*

Se pide encontrar «un plano que pase por la recta de intersección entre *\({\pi \_1}\)* y *\({\pi \_2}\)*«, entonces podemos armar el haz de planos que pasa por dicha recta:

\[\alpha \left( {x + 2y + 3z + 1} \right) + \beta \left( {3x – 5y + z + 10} \right) = 0\]

**Parte A**

Para que el plano sea paralelo al eje *\(x\)* su vector normal debe ser *\(\vec n = \left( {0,\;b,\;c} \right)\)*. O sea, el plano debe ser de la forma *\(by + cz + d = 0\)*.

Reescribimos el haz como sigue:

![haz de planos](https://aga.frba.utn.edu.ar/wp-content/uploads/2016/09/haz-de-planos.png)

Para que sea paralelo al eje *\(x\)*, *\(\alpha + 3\beta = 0\;\; \Rightarrow \alpha = – 3\beta \)*

Reemplazando:

\[ – 11\beta y – 8\beta z + 7\beta = 0\]

\[\beta \;\left( { – 11y – 8z + 7} \right) = 0\]

\[{\pi \_3}\;\;:\;\;\; – 11y – 8z + 7 = 0\]

**Parte B**

Ahora queremos un plano del haz que sea perpendicular al plano *\(x + y + z = 0\)*. Dos planos son perpendiculares si sus vectores normales son perpendiculares.

Luego:

\[\left( {1,1,1} \right)\left( {\alpha + 3\beta ,2\alpha – 5\beta ,3\alpha + \beta } \right) = 0\;\]

\[6\alpha – \beta = 0\]

\[\beta = 6\alpha \]

Reemplazando:

\[19\alpha x – 28\alpha y + 9\alpha z + 61\alpha = 0\]

\[\alpha \left( {19x – 28y + 9z + 61} \right) = 0\]

\[19x – 28y + 9z + 61 = 0\]

### Videos Relacionados con Haz de Planos
