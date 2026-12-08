# Mecánica de medios deformables y sismología del interior de Encélado

**Proyecto final de Dinámica de Medios Deformables**  
**Sonia Pérez — Facultad de Ciencias**

## Resumen

Encélado, luna helada de Saturno, es un objetivo relevante para la geofísica planetaria y la astrobiología debido a su corteza de hielo, su océano subsuperficial y su núcleo rocoso. En el polo sur se encuentran las *Tiger Stripe Fractures* (TSF), fracturas asociadas con géiseres que expulsan vapor de agua, sales y compuestos orgánicos. La actividad tectónica y térmica de esta región está modulada por el forzamiento periódico de marea que produce Saturno.

Este trabajo integra los principios de la mecánica de medios continuos y deformables con los resultados de estudios de propagación sísmica en Encélado. Se describen las ecuaciones de balance, los modelos elásticos, viscoelásticos y termoelásticos, y los mecanismos por los que las mareas pueden contribuir a la deformación y fractura de la litosfera. También se examina cómo las ondas sísmicas interactúan con la corteza de hielo, el océano y el núcleo, y cómo la heterogeneidad tridimensional de la corteza afecta sus tiempos de llegada y amplitudes.

Por último, se resumen los modelos estructurales y métodos computacionales empleados por Dapré e Irving (2024, 2025), junto con las implicaciones de sus resultados para una futura misión con un único sismómetro en superficie. La comparación entre ondas guiadas por la corteza y fases que atraviesan el núcleo muestra que ambas pueden aportar información distinta sobre la estructura interna de Encélado.


**Objetivo general**

Caracterizar el efecto de la heterogeneidad de espesor y temperatura de la capa de hielo de Encelado y la estructura del núcleo sobre la propagación de ondas elásticas P y S, mediante análisis teórico de reflexión/transmisión y tiempos de viaje.

<!---
**Objetivos específicos**

1. Derivar las ecuaciones de Lamé para un medio isótropo con propiedades ($\lambda$, $\mu$, $\rho$) variables con la profundidad, y obtener los coeficientes de reflexión y transmisión en la interfaz hielo–océano en función del espesor y del perfil térmico.
2. Calcular tiempos de viaje mediante la aproximación de rayos (WKBJ) para fases representativas (PeP, SeS y sus múltiplos) en escenarios de hielo delgado (20 km) y grueso (40 km).
3. **Validar los cálculos analíticos mediante ObsPy TauP**, generando curvas de tiempo-distancia para las mismas fases y modelos, y comparando cuantitativamente con las tendencias reportadas en Dapré & Irving (2024).
4. **Implementar una simulación 1D conceptual con Deepwave** para una capa de hielo homogénea con contraste de impedancia hielo–océano, con el fin de visualizar la generación de fases reflejadas y transmitidas, y discutir sus limitaciones frente a los modelos analíticos.
5. Discutir cualitativamente el acoplamiento tidal como mecanismo generador de la sismicidad en las Tiger Stripe Fractures y su relación con la ubicación de la fuente.
-->

## 1. Introducción y contexto geofísico

Encélado tiene un radio aproximado de \(252\ \text{km}\) y está compuesto, según los modelos considerados, por una corteza exterior de hielo, un océano global de agua líquida y un núcleo rocoso de silicatos, posiblemente poroso o serpentinizado. Las observaciones de la sonda *Cassini* revelaron géiseres o *plumes* en el polo sur, donde se encuentran cuatro grandes fracturas tectónicas conocidas como *Tiger Stripe Fractures*.

Estas fracturas penetran la corteza y permiten la expulsión de vapor de agua, sales y compuestos orgánicos. Su actividad se relaciona con las mareas gravitacionales de Saturno, que varían a lo largo de la órbita ligeramente excéntrica de Encélado. El periodo orbital es de aproximadamente \(1.37\) días y la excentricidad orbital es \(e \approx 0.0047\).

Desde la mecánica de medios deformables, el estudio de Encélado requiere considerar conjuntamente:

1. La respuesta elástica y viscoelástica de la corteza helada, cuya temperatura puede variar aproximadamente entre \(35\) y \(273\ \text{K}\).
2. El comportamiento del océano subsuperficial, que no puede sostener esfuerzos cortantes.
3. La transferencia de esfuerzos y la disipación de energía de marea en el núcleo rocoso poroso.
4. La propagación de ondas sísmicas P, S, de superficie y de fases transmitidas por el núcleo.

El objetivo general de este trabajo es caracterizar cómo la heterogeneidad del espesor y la temperatura de la capa de hielo, así como la estructura del núcleo, afectan la propagación de ondas elásticas P y S. Para ello se consideran la reflexión y transmisión en las interfaces y los tiempos de viaje de fases sísmicas.

El alcance teórico y de simulación comprende la formulación de las ecuaciones de Lamé para medios isotrópicos con propiedades variables con la profundidad; el análisis de coeficientes de reflexión y transmisión en la interfaz hielo–océano; el cálculo de tiempos de viaje mediante aproximación de rayos (WKBJ) para fases como PeP y SeS y sus múltiplos; la posible comparación con curvas calculadas mediante ObsPy TauP y tendencias descritas por Dapré e Irving (2024); y una simulación conceptual 1D de una capa de hielo con contraste de impedancia hielo–océano mediante Deepwave. También se considera cualitativamente el acoplamiento entre las mareas y la sismicidad de las TSF, así como la relación entre la ubicación de las fuentes y las observaciones sísmicas.

## 2. Fundamentos de mecánica de medios continuos

### 2.1. Esfuerzo, deformación y ecuaciones de balance

El estado de esfuerzos en un punto de un medio continuo se representa mediante el tensor de Cauchy, \(\boldsymbol{\sigma}\), cuyas componentes son \(\sigma_{ij}\). En ausencia de momentos de par externos, el balance del momento angular requiere que sea simétrico:

\[
\sigma_{ij}=\sigma_{ji}.
\]

Para pequeñas deformaciones, el tensor de deformación infinitesimal se obtiene a partir del campo de desplazamientos \(\mathbf{u}\):

\[
\mathbf{E}
=\frac{1}{2}\left(\nabla\mathbf{u}+(\nabla\mathbf{u})^T\right),
\]

o, en notación de índices,

\[
E_{ij}
=\frac{1}{2}\left(
\frac{\partial u_i}{\partial x_j}
+\frac{\partial u_j}{\partial x_i}
\right)
=u_{(i,j)}.
\]

La conservación de la masa se expresa mediante la ecuación de continuidad:

\[
\frac{\partial\rho}{\partial t}
+\nabla\cdot(\rho\mathbf{u})=0,
\]

donde \(\rho\) es la densidad y \(\mathbf{u}\) representa el campo de velocidad. En una formulación material también puede escribirse como

\[
\frac{D\rho}{Dt}+\rho\,\operatorname{div}(\mathbf{v})=0.
\]

Para un material incompresible de densidad constante, la condición se reduce a

\[
\nabla\cdot\mathbf{u}
=\epsilon_{kk}
=\frac{\partial u_k}{\partial x_k}
=0.
\]

La conservación del momento lineal está gobernada por la ecuación de movimiento de Cauchy:

\[
\rho\frac{D\mathbf{u}}{Dt}
=\nabla\cdot\boldsymbol{\sigma}+\rho\mathbf{b},
\]

o, en índices,

\[
\rho\left(
\frac{\partial u_i}{\partial t}
+u_j\frac{\partial u_i}{\partial x_j}
\right)
=\frac{\partial\sigma_{ij}}{\partial x_j}+\rho b_i.
\]

Aquí, \(\mathbf{b}\) es la fuerza de cuerpo por unidad de masa; en Encélado incluye la aceleración gravitatoria y las contribuciones variables asociadas con las mareas de Saturno.

### 2.2. Modelos constitutivos

Las relaciones constitutivas describen cómo responden los materiales a los esfuerzos y las deformaciones. En Encélado, las propiedades cambian entre la corteza fría, el hielo basal cálido, el océano y el núcleo rocoso.

#### Elasticidad lineal

Para un sólido isotrópico linealmente elástico, la ley de Hooke relaciona esfuerzos y deformaciones mediante los parámetros de Lamé, \(\lambda\) y \(\mu\):

\[
\sigma_{ij}
=\lambda\epsilon_{kk}\delta_{ij}
+2\mu\epsilon_{ij}.
\]

El módulo de corte es \(\mu=G\), y \(\lambda=K-\frac{2}{3}\mu\), donde \(K\) es el módulo de compresibilidad volumétrica. En términos del módulo de Young \(E\) y el coeficiente de Poisson \(\nu\), la relación inversa es

\[
\epsilon_{ij}
=\frac{1+\nu}{E}\sigma_{ij}
-\frac{\nu}{E}\sigma_{kk}\delta_{ij}.
\]

En notación de Voigt, la relación constitutiva se escribe como

\[
\{\sigma\}=[\mathcal{C}]\{\varepsilon\},
\]

donde \([\mathcal{C}]\) es la matriz de rigidez de dimensión \(6\times6\). La simetría del material determina cuántas constantes elásticas independientes se necesitan: dos para un material isotrópico, nueve para uno ortótropo y trece para uno monoclínico. Las propiedades isotrópicas pueden representar una aproximación para el hielo; las descripciones ortótropas o monoclínicas permiten considerar orientaciones preferenciales de microfracturas o planos de simetría estructural.

#### Viscoelasticidad

El hielo basal, más cálido y cercano al océano, puede presentar una respuesta viscoelástica y disipativa. Para un flujo de cortante simple, una relación constitutiva del tipo Maxwell se expresa como

\[
\sigma_{21}+k_0\dot{\sigma}_{21}
=2\eta E_{12},
\]

o, para la componente desviadora,

\[
s_{ij}+k_0\dot{s}_{ij}
=2\eta\dot{e}_{ij}.
\]

Aquí, \(\eta\) es la viscosidad dinámica, \(e_{ij}\) es la tasa de deformación desviadora y \(k_0\) es el tiempo de memoria o de relajación. Para el modelo de Maxwell,

\[
\tau_M=\frac{\eta}{\mu}.
\]

La relación entre este tiempo de relajación y el periodo orbital de Saturno, aproximadamente \(1.18\times10^5\ \text{s}\), determina la respuesta del material a la carga de marea. La respuesta viscoelástica tiene desfase entre esfuerzo y deformación, disipa energía y contribuye a la atenuación anelástica.

El factor de calidad sísmica \(Q\) describe la atenuación y puede relacionarse con el desfase \(\phi\) mediante

\[
Q^{-1}(\omega,T)=\tan\phi(\omega,T),
\]

donde \(\omega\) es la frecuencia angular y \(T\) la temperatura. La atenuación aumenta al aproximarse a la temperatura de fusión, de modo que el hielo basal cálido puede atenuar las ondas más que la corteza somera y fría.

#### Termoelasticidad

El acoplamiento entre deformación y temperatura puede expresarse mediante la energía libre de Helmholtz por unidad de masa, \(\psi(\mathbf{E},T)\). Una expansión cuadrática es

\[
\begin{aligned}
\psi(\mathbf{E},T)={}&
\frac{1}{2\rho_0}(\mathbf{E}-\mathbf{E}_0):
\mathbb{C}:(\mathbf{E}-\mathbf{E}_0)\\
&-\frac{1}{\rho_0}(T-T_0)\mathbf{A}:
(\mathbf{E}-\mathbf{E}_0)\\
&+c_v\left[(T-T_0)-T\ln\left(\frac{T}{T_0}\right)\right],
\end{aligned}
\]

donde \(\mathbb{C}\) es el tensor elástico de cuarto orden, \(\mathbf{A}=\mathbb{C}:\boldsymbol{\alpha}\) representa la contribución de las tensiones térmicas, \(\boldsymbol{\alpha}\) es el tensor de expansión térmica, \(c_v\) es el calor específico a volumen constante y \(\rho_0\) es la densidad de referencia a temperatura \(T_0\). Al derivar respecto de la deformación se obtiene

\[
\boldsymbol{\sigma}
=\mathbb{C}:(\mathbf{E}-\mathbf{E}_0)
-\mathbf{A}(T-T_0).
\]

Este modelo relaciona deformación mecánica y temperatura. Un gradiente térmico de aproximadamente \(200\ \text{K}\) entre la superficie helada y el océano puede generar esfuerzos térmicos importantes.

En conjunto, estos modelos describen distintos regímenes: la elasticidad lineal aproxima la respuesta reversible de la corteza fría; la viscoelasticidad representa la disipación del hielo basal; y la termoelasticidad incorpora el efecto de los gradientes térmicos sobre los esfuerzos.

## 3. Forzamiento de marea, deformación y actividad tectónica

En ausencia de excentricidad orbital, el interior puede aproximarse como un sistema en equilibrio hidrostático, donde el gradiente de presión compensa las fuerzas de cuerpo:

\[
\nabla p=\rho\mathbf{b}.
\]

Sin embargo, la órbita excéntrica de Encélado produce variaciones periódicas en la magnitud y dirección del potencial gravitatorio de Saturno. La fuerza de cuerpo puede expresarse como

\[
\mathbf{b}(\mathbf{x},t)
=\mathbf{g}_0(\mathbf{x})
+\mathbf{g}_{\text{marea}}(\mathbf{x},t),
\]

y la contribución de marea deriva del potencial \(U_{\text{tide}}\):

\[
\mathbf{b}^{\text{tide}}
=-\nabla U_{\text{tide}}(r,\theta,\phi,t).
\]

La presión hidrostática corresponde a la parte esférica del esfuerzo, mientras que la deformación por marea genera variaciones en su parte desviadora:

\[
\mathbf{s}
=\boldsymbol{\sigma}
-\frac{1}{3}\operatorname{Tr}(\boldsymbol{\sigma})\mathbf{1},
\]

o

\[
s_{ij}
=\sigma_{ij}
-\frac{1}{3}\sigma_{kk}\delta_{ij}.
\]

El tensor desviador representa la distorsión y almacena energía elástica. En el informe se estiman fluctuaciones de esfuerzo flexural y cortante del orden de \(10\) a \(100\ \text{kPa}\). Estas variaciones pueden favorecer la nucleación de fallas y la apertura de las TSF.

La plastificación puede evaluarse mediante criterios como von Mises y Tresca. Para von Mises,

\[
J_2=\frac{1}{2}\mathbf{s}:\mathbf{s}
=\frac{1}{2}s_{ij}s_{ij},
\]

y la fluencia ocurre cuando

\[
\mathcal{F}(J_2,\sigma_Y)
=\sqrt{3J_2}-\sigma_Y=0,
\]

donde \(\sigma_Y\) es el límite de cedencia. Para Tresca, la fluencia se inicia cuando el esfuerzo cortante máximo alcanza el límite \(k\):

\[
\mathcal{F}(\boldsymbol{\sigma},k)
=|\sigma_1-\sigma_3|-2k=0,
\qquad
\tau_{\max}=\frac{|\sigma_1-\sigma_3|}{2}=k,
\]

con \(\sigma_1\geq\sigma_2\geq\sigma_3\) como esfuerzos principales.

En el criterio de von Mises, la dirección del flujo plástico se obtiene del gradiente de la función de fluencia. Como

\[
\frac{\partial J_2}{\partial\boldsymbol{\sigma}}
=\mathbf{s},
\]

la normal de flujo es

\[
\begin{aligned}
\mathbf{n}
&=\frac{\partial\mathcal{F}}{\partial\boldsymbol{\sigma}}
=\frac{\partial(\sqrt{3J_2}-\sigma_Y)}
{\partial\boldsymbol{\sigma}}\\
&=\frac{3}{2\sqrt{3J_2}}\mathbf{s}
=\sqrt{\frac{3}{2}}\frac{\mathbf{s}}{\|\mathbf{s}\|},
\end{aligned}
\]

donde \(\|\mathbf{s}\|=\sqrt{\mathbf{s}:\mathbf{s}}=\sqrt{2J_2}\). Esta normal determina la dirección de la deformación inelástica.

El mecanismo propuesto para relacionar las mareas con la tectónica comprende cuatro etapas: acumulación cíclica de esfuerzos desviadores; relajación viscoelástica en el hielo basal cálido, con disipación de energía; superación del límite de cedencia en la litosfera; y nucleación o propagación de fallas y grietas, incluidas las TSF. La actividad tectónica resultante puede reabrir conductos y favorecer el criovolcanismo. La estructura fracturada y anisotrópica también puede modificar la velocidad, atenuación y dirección de propagación de las ondas sísmicas.

## 4. Estructura interna y modelos sísmicos

Dapré e Irving (2024, 2025) estudiaron modelos con variaciones en la corteza de hielo, el océano y el núcleo. Entre los modelos considerados se encuentran:

| Modelo | Corteza de hielo | Océano líquido | Núcleo de silicato |
| --- | --- | --- | --- |
| **SingleCore** (promedio 1D) | 20 km | 50 km, \(V_p=1400\ \text{m/s}\) | Homogéneo comprimido, \(R_c=182\ \text{km}\) |
| **LayeredCore** (promedio 1D) | 20 km | 43 km, \(V_p=1400\ \text{m/s}\) | 30 km de antigorita sobre olivino seco |
| **ThickIce** (hielo grueso) | 40 km | 27 km, \(V_p=1400\ \text{m/s}\) | Capa serpentinizada delgada de 4 km |
| **SealedCore** (heterogéneo 2D/3D) | Variable | Variable | Capa serpentinizada expandida o rehidratada |

Estos modelos permiten examinar cómo la variación del espesor del hielo, la composición del núcleo y la estructura de sus capas influyen en las trayectorias y tiempos de viaje sísmicos.

## 5. Propagación de ondas y guía de onda cortical

La propagación de ondas elásticas se describe mediante la ecuación de Navier–Cauchy:

\[
\rho\frac{\partial^2\mathbf{u}}{\partial t^2}
=(\lambda+\mu)\nabla(\nabla\cdot\mathbf{u})
+\mu\nabla^2\mathbf{u}
+\rho\mathbf{b}.
\]

Las ondas interactúan con la corteza de hielo, el océano y el núcleo. En las interfaces se producen reflexión, refracción, conversión de fases y dispersión. La partición de energía depende, entre otros factores, del contraste de impedancia \(Z=\rho V\).

En la interfaz hielo–océano, el océano líquido no sostiene esfuerzos de corte: \(\mu_{\text{océano}}=0\) y \(V_{s,\text{océano}}=0\). Por ello, las ondas S incidentes desde el hielo se reflejan totalmente en esa interfaz, de modo que \(|R_{SS}|=1\). Las ondas P, en cambio, pueden transmitirse al océano.

La superficie libre de la corteza, en \(z=0\), satisface la condición de tracciones nulas, \(\boldsymbol{\sigma}\cdot\mathbf{n}=\mathbf{0}\). Junto con la interfaz basal hielo–océano, esta frontera favorece el atrapamiento de energía dentro de la capa helada. La corteza puede actuar como una guía de onda sísmica: las reflexiones múltiples corticales y las ondas de superficie Rayleigh y Love pueden producir señales de gran amplitud y duración. La energía de fuentes someras, como fallamiento por marea o actividad criovolcánica en las TSF, puede quedar canalizada en la corteza, limitando la fracción que llega al océano y al núcleo.

La variación tridimensional del espesor cortical —desde menos de \(5\ \text{km}\) cerca del polo sur hasta más de \(35\ \text{km}\) en el ecuador y latitudes medias— dispersa y distorsiona los frentes de onda, puede generar reflexiones múltiples e interferencia destructiva, y modifica los tiempos de llegada.

| Ondas canalizadas en la corteza | Fases transmitidas a capas profundas |
| --- | --- |
| Incluyen ondas de superficie (Rg y Love) y múltiples corticales, como \(P_{\text{ice}}P_{\text{ice}}\), \(S_{\text{ice}}S_{\text{ice}}\) y \(P_{\text{ice}}S_{\text{ice}}\). | Incluyen ondas compresionales que atraviesan el océano y el núcleo, como \(P_{\text{core}}\), PKP y PFPFP, además de reflexiones en el fondo oceánico o en el núcleo, como \(P_{\text{ocean}}P\) y ScP. |
| Retienen gran parte de la energía de fuentes someras por la reflexión en la base de la corteza. | Pueden aportar información sobre el espesor del océano, la rigidez del núcleo y la porosidad de los silicatos. |
| Pueden dominar el sismograma de superficie con amplitudes elevadas y trenes de onda largos. | Su amplitud puede ser varios órdenes de magnitud menor debido a la refracción y la divergencia esférica. |
| Son sensibles a la estructura somera, los gradientes térmicos, las microfracturas y las variaciones del espesor del hielo. | Pueden registrar la estructura profunda del núcleo y del océano. |

## 6. Fases sísmicas y diagnóstico del interior

La nomenclatura de fases utilizada por Stähler et al. (2018) y ampliada por Dapré e Irving describe las trayectorias de las ondas a través de las capas de Encélado:

- **P y S:** ondas compresionales y de corte que se propagan en el hielo o en el núcleo.
- **e:** reflexión en la base de la corteza de hielo, en la interfaz hielo–océano.
- **F:** onda compresional que se propaga por el océano fluido.
- **o:** reflexión en la interfaz océano–núcleo.
- **PFPFP:** fase compresional que se origina en el hielo, atraviesa el océano como onda F, cruza el núcleo como onda P, vuelve a atravesar el océano y retorna a la superficie.
- **P(FoF)\(_N\)FoFP:** reverberaciones múltiples dentro del océano subsuperficial.

Las fases transmitidas por el núcleo, equivalentes a \(P_{\text{core}}\) y PKP, pueden refractarse hacia el océano, entrar en el núcleo rocoso y retornar a la corteza. Si el núcleo es muy poroso, su módulo de compresibilidad efectivo y sus velocidades sísmicas \(V_p\) y \(V_s\) pueden reducirse. Esto produciría retrasos medibles y atenuación espectral asociada con el flujo de fluidos intergranulares.

Las fases reflejadas en la interfaz océano–núcleo, como \(P_{\text{ocean}}P\) y ScP, ofrecen información complementaria. La relación entre la amplitud de una fase reflejada y la de una transmitida puede ayudar a distinguir variaciones en el espesor del océano de cambios en la porosidad del núcleo. El análisis de cocientes espectrales y de dispersión de fase entre \(P_{\text{ocean}}P\) y \(P_{\text{core}}\) también puede contribuir a estimar la porosidad: un núcleo muy poroso y permeado por agua podría producir un corrimiento hacia frecuencias más bajas por atenuación anelástica.

Aunque la corteza puede atenuar fuertemente las ondas profundas, el modelado indica que algunas fases que entran al núcleo con ángulos de salida empinados, como PFPFP y PFPPFP, pueden escapar con rapidez de la zona caliente de alta atenuación del hielo basal polar. En el estudio citado se estiman amplitudes cercanas a \(10^{-6}\ \text{m/s}^2\), superiores en dos órdenes de magnitud al nivel de ruido indicado para el sismómetro de periodo corto de la misión *InSight* (\(<10^{-8}\ \text{m/s}^2\)). La atenuación basal, por tanto, no necesariamente impide la detección de ondas profundas y puede actuar como filtro de parte del ruido secundario.

## 7. Modelado computacional y resultados de los estudios

En los trabajos de Dapré e Irving se emplearon métodos distintos para estudiar la estructura y la propagación de ondas:

1. **Modelado 1D (2024):** se utilizó AxiSEM con mallas axisimétricas y frecuencias de hasta \(8\ \text{Hz}\), junto con un filtro de paso de banda de \(1\) a \(6\ \text{Hz}\).
2. **Modelado 2D y 3D (2025):** se utilizó el código de elementos finitos espectrales AxiSEM3D, con frecuencia de malla de \(4\ \text{Hz}\). Los modelos incorporaron topografía 3D de la corteza basada en Hemingway y Mittal (2019) y Čadek et al. (2019), además de perfiles térmicos bidimensionales \(T(r,\theta,\phi)\).

Los resultados 3D indican que las variaciones del espesor de la corteza pueden modificar los tiempos de llegada de ondas de cuerpo en aproximadamente \(\pm5\)–\(10\ \text{s}\), una perturbación comparable, aunque menor, que los retrasos de \(30\)–\(40\ \text{s}\) asociados con variaciones estructurales del núcleo. La topografía basal funciona como una lente elástica y distorsiona los tiempos de viaje, por lo que métodos como los cocientes espectrales horizontal/vertical (H/V) y las funciones de receptor podrían ayudar a separar respuestas internas de efectos topográficos.

Para un proyecto teórico y de simulación de menor escala, el análisis puede complementar estos resultados con aproximaciones WKBJ para tiempos de viaje de fases como PeP y SeS y sus múltiplos, comparación de curvas mediante ObsPy TauP y una simulación conceptual 1D de una capa de hielo homogénea con contraste de impedancia hielo–océano mediante Deepwave. Esta última permitiría visualizar fases reflejadas y transmitidas, teniendo en cuenta sus limitaciones frente a los modelos analíticos y tridimensionales. La comparación con Dapré e Irving serviría como referencia para evaluar tendencias, no como sustituto de sus modelos 2D y 3D.

## 8. Implicaciones para futuras misiones

La observación desde una única estación en superficie presenta dos desafíos principales: la amplitud de las ondas atrapadas en la corteza puede enmascarar las fases profundas, y la heterogeneidad de la corteza puede sesgar los tiempos de viaje. Para maximizar el retorno científico, se recomienda emplear sismómetros de tres componentes, que permitan analizar polarización y estimar el azimut de origen de los sismos. También sería útil priorizar algoritmos de filtrado polarizado y trazado de rayos para identificar las fases profundas de menor amplitud, y aplicar cocientes espectrales y funciones de receptor para reducir sesgos asociados con la topografía.

Los informes presentan dos recomendaciones de ubicación que responden a énfasis distintos:

- Una ubicación a **\(20^\circ\)–\(30^\circ\)** de distancia epicentral respecto del polo sur busca combinar la observación de ondas guiadas en el hielo, reverberaciones oceánicas P(FoF)\(_N\)FoFP y fases que muestrean el núcleo, como PFPFP. También se propone que esta franja evite la atenuación basal extrema del polo sur inmediato y ofrezca condiciones favorables de visibilidad y luz solar.
- Una distribución más amplia, de **\(\Delta\sim30^\circ\)–\(90^\circ\)**, se plantea para favorecer la identificación de fases transmitidas por el núcleo fuera de la ventana codal de mayor amplitud de las ondas superficiales atrapadas.

Estas franjas no son idénticas: la primera prioriza registrar simultáneamente distintos tipos de fases en un sitio de aterrizaje, mientras que la segunda destaca la geometría que puede facilitar la separación de señales globales de núcleo. La elección final dependería de cuál sea el objetivo principal de la misión y de cómo se resuelva el compromiso entre amplitud de las ondas guiadas, visibilidad de las fases profundas y condiciones del sitio.

## 9. Conclusiones

La mecánica de medios deformables proporciona el marco para relacionar las fuerzas de marea con la deformación, la disipación y la propagación de ondas en Encélado. La corteza fría puede aproximarse como un sólido elástico, mientras que el hielo basal cálido requiere considerar efectos viscoelásticos, atenuación y acoplamiento termoelástico.

Las mareas asociadas con la órbita excéntrica pueden generar esfuerzos desviadores cíclicos. Al combinarse con la relajación viscoelástica y la resistencia limitada del hielo, estos esfuerzos pueden contribuir a la actividad tectónica de las TSF y a la apertura de conductos criovolcánicos. La estructura tectónica resultante, heterogénea y anisotrópica, puede modificar la propagación sísmica.

La interfaz hielo–océano refleja las ondas S e impide su transmisión al fluido, favoreciendo el atrapamiento de parte de la energía en la corteza. En contraste, ciertas ondas P pueden atravesar el océano y el núcleo, y aportar información sobre el espesor del océano, la rigidez y porosidad del núcleo y la estructura interna global. La variación 3D del espesor del hielo altera los tiempos de llegada, por lo que debe considerarse al interpretar datos de una estación sísmica única.

Los modelos 2D y 3D de Dapré e Irving muestran que, pese a la atenuación y al predominio de las ondas guiadas, algunas fases profundas pueden conservar amplitudes potencialmente detectables. En consecuencia, una estrategia de observación debería combinar el análisis de ondas corticales con técnicas para identificar fases oceánicas y transmitidas por el núcleo, y seleccionar el sitio de aterrizaje según las fases que se desee priorizar.

## 10. Referencias

1. Dapré, K., & Irving, J. C. E. (2024). Global seismology in the interior of Enceladus. *Icarus, 408*, 115806. https://doi.org/10.1016/j.icarus.2023.115806
2. Dapré, K., & Irving, J. C. E. (2025). Seismic wavefield modeling of Enceladus: Challenges and opportunities presented by a 3D ice shell. *Journal of Geophysical Research: Planets, 130*(1), e2024JE008644. https://doi.org/10.1029/2024JE008644
3. Čadek, O., Tobie, G., Van Hoolst, T., Massé, M., Choblet, G., Lefèvre, A., et al. (2016). Enceladus’s internal ocean and ice shell constrained from Cassini gravity, shape, and libration data. *Geophysical Research Letters, 43*(11), 5653–5660. https://doi.org/10.1002/2016GL068634
4. Čadek, O., Souček, O., Běhounková, M., Choblet, G., Tobie, G., & Hron, J. (2019). Long-term stability of Enceladus’ uneven ice shell. *Icarus, 319*, 476–484. https://doi.org/10.1016/j.icarus.2018.10.003
5. Hemingway, D. J., & Mittal, T. (2019). Enceladus’s ice shell thickness as constrained by gravity and topography. *Icarus, 332*, 111–115.
6. Stähler, S. C., Panning, M. P., Vance, S. D., Lorenz, R. D., van Driel, M., Nissen-Meyer, T., & Kedar, S. (2018). Seismic wave propagation in icy ocean worlds. *Journal of Geophysical Research: Planets, 123*(1), 206–232. https://doi.org/10.1002/2017JE005338
7. Spurk, J. H., & Aksel, N. (2008). *Fluid Mechanics* (2.ª ed.). Springer-Verlag.
8. Viniegra, F. (2008). *Mecánica del cuerpo deformable* (borrador). Facultad de Ciencias, UNAM.
9. Chaves, E. W. V. (2013). *Notes on Continuum Mechanics*. Springer Science & Business Media.
10. Ortiz Prado, A. *Apuntes de Mecánica del Medio Continuo*. Facultad de Ingeniería, UNAM.
11. Lognonné, P., Banerdt, W. B., Giardini, D., Pike, W. T., Christensen, U., et al. (2019). SEIS: InSight’s seismic experiment for internal structure of Mars. *Space Science Reviews, 215*(1), 12.
12. MacKenzie, S. M., Neveu, M., Davila, A. F., Lunine, J. I., Craft, K. L., et al. (2021). The Enceladus Orbilander mission concept: Balancing return and resources in the search for life. *The Planetary Science Journal, 2*(2), 77.

