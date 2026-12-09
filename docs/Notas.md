# Notas por diapositiva 

Notas para la presentación del proyecto final de DMD. https://canva.link/7bzf1cjrw3ki7rv

## P-01 ENCÉLADO

Plantear el sistema:
Encélado es una luna pequeña de Saturno que está compuesta principalmente por agua.

Puntos relevantes 1-4.

## P-02 TIGER STRIPES

La fuerza de marea y la interacción de interfaces y temperaturas provocan las fallas Tiger Stripe.

Son una fuente sísmica constante (hielomotos).

**Consideramos la fuente sísmica similar a un monopolo.**

## P-03 MODELAR ENCÉLADO

En los dos artículos estudiados se proponen modelos de Encélado de distintas dimensiones.

En 2025 se introduce principalmente la variación del espesor del hielo en latitud y longitud de Encélado.

## P-04 COMPOSICIÓN DEL NÚCLEO Y REOLOGÍA DEL HIELO 

En los dos artículos estudiados se proponen modelos de Encélado de distintas dimensiones.

En 2025 se introduce principalmente la variación del espesor del hielo en latitud y longitud de Encélado.

### Núcleo

#### Porosidad superficial


$$
\phi(r) = \phi_1 \exp(-c P(r)/P_c)
$$

Depende de la presión de cierre ($P_c$), la densidad de grano ($\rho_s$) y el coeficiente de profundidad $c$ constante (dado por el material).

A su vez, la presión de cierre ($P_c$) depende de la densidad aparente del material por encima del radio $r$, la cual a su vez depende del perfil de porosidad y de la densidad de grano seleccionada.



#### Velocidades en el núcleo

$$
\frac{1}{V_P} = \frac{\phi}{V_f} + \frac{1 - \phi}{V_m}
$$

**$V_P$ es la velocidad volumétrica de compresión, $V_f$ es la velocidad del fluido a compresión y $V_m$ es la velocidad de la matriz a compresión.**

Adoptamos valores de $V_m$ de $6500\,\mathrm{m\,s^{-1}}$ y $7600\,\mathrm{m\,s^{-1}}$, en línea con una composición basada en anortita y olivino del núcleo, respectivamente.

### Hielo

#### Temperatura del hielo

$$
T(r, \theta, \phi) = T_s(\phi) + \frac{T_0 - T_s(\phi)}{1 - R_0(\theta, \phi)/R(\theta, \phi)} \left( \frac{R_0(\theta, \phi)}{r} - \frac{R_0(\theta, \phi)}{R(\theta, \phi)} \right)
$$


Temperatura $T(r, \theta, \phi)$ en un radio $r$, longitud $\theta$ y latitud $\phi$.

Temperatura basal $T_0$ en el radio basal $R_0(\theta, \phi)$ y la temperatura superficial $T_s(\phi)$ en el radio máximo $R(\theta, \phi)$.

**Hay un gradiente de temperatura, lo cual afecta cómo las ondas viajan por el hielo. En particular, el hielo "caliente" se comporta como un material viscoelástico y atenúa las ondas.**

## P-05 LAS ONDAS COMO SONDAS

La gran propuesta del trabajo de las investigadoras Jessica Irving y Kat Dapré es **simular el comportamiento de las ondas sísmicas** de Encélado y analizar la **información que nos pueden dar** sobre la estructura de este.

* Nomenclatura

* Ondas clave

## P-06 INFORMACIÓN Y MODELOS

FIGURA 6.
Ejemplifica cómo la elección de modelo cambia el tiempo de llegada de las ondas.

a) **Retraso en el tiempo de llegada** de la fase entre el modelo con corteza de hielo **2D** (que varía únicamente con la latitud) y el modelo **1D** uniforme de referencia (20 km de hielo constante).

PD. **Interpretación**: Dado que la corteza 2D es mucho más delgada en las regiones polares que en el modelo 1D, la onda pasa más tiempo viajando en el océano líquido (donde las ondas sísmicas son más lentas), generando un retraso acumulado [4]. Como el modelo 2D es axisimétrico, las variaciones de tiempo forman **franjas horizontales perfectas paralelas a la latitud**.


b) Muestra el retraso en el tiempo de llegada entre el modelo tridimensional completo **3D** (con variaciones reales de grosor en latitud y longitud) y el modelo **1D** uniforme.

PD. **Interpretación**: Los contornos de retardo de tiempo siguen directamente las líneas de contorno de **grosor topográfico de la corteza 3D**. A diferencia del patrón 2D, aquí aparecen variaciones irregulares debido a las heterogeneidades longitudinales de la corteza de hielo.

c) Desviación neta de tiempo de viaje entre el modelo 3D y el modelo 2D.

PD. **Interpretación**: Aísla el efecto exclusivo de las **heterogeneidades longitudinales**. Muestra que las variaciones asociadas a la longitud provocan desviaciones adicionales de entre **$-7\,\mathrm{s}$ y $+4\,\mathrm{s}$** respecto al patrón latitudinal promedio (2D). Demuestra que el modelo 2D captura la tendencia general, pero la estructura 3D añade pequeñas fluctuaciones locales en los tiempos de viaje.

### Cualidades y propiedades físicas de las ondas sísmicas

...

## P-07 SISMOGRAMA SINTÉTICO

Gran parte de los resultados del análisis es la obtención de sismogramas sintéticos.

Podemos ver en la figura la amplitud, la forma y el tiempo de detección de las distintas fases según la simulación en diferentes latitudes y longitudes.

De esta manera logramos obtener una especie de "firma" o "huella digital" de cada fase. 

## P-08 DETECTABILIDAD Y MECANISMOS FOCALES

Partiendo de los sismogramas sintéticos, ¿qué podemos esperar si ponemos un sismógrafo real en Encélado?

$M_w$ en escala de **magnitud de momento**

* sismicidad regular

* señales dos órdenes de magnitud más fuertes que el ruido.

Dos tipos de radiación según el tipo de falla.

## P-09 HACIA ENCÉLADO: ORBILANDER

A partir del análisis de los sismogramas y tomando en cuenta los requerimientos para una misión a Encélado, las autoras proponen un lugar de aterrizaje de 20 a 30 grados del polo sur.

## P-10 CONCLUSIONES

Para concluir, destacar dos cosas:
