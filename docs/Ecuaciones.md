# Ecuaciones

Este documento reúne las ecuaciones utilizadas en la presentación del proyecto final de Dinámica de Medios Deformables (DMD).

Las expresiones matemáticas se escriben en sintaxis LaTeX y se renderizan con KaTeX mediante la extensión [Markdown Preview Enhanced](https://marketplace.visualstudio.com/items?itemName=shd101wyy.markdown-preview-enhanced) para Visual Studio Code.

## Ecuaciones por diapositiva

### Diapositiva X


#### Temperatura del hielo

$$
T(r, \theta, \phi) = T_s(\phi) + \frac{T_0 - T_s(\phi)}{1 - R_0(\theta, \phi)/R(\theta, \phi)} \left( \frac{R_0(\theta, \phi)}{r} - \frac{R_0(\theta, \phi)}{R(\theta, \phi)} \right)
$$


Temperatura \(T(r, \theta, \phi)\) en un radio \(r\), longitud \(\theta\) y latitud \(\phi\) para valores asumidos de la temperatura basal \(T_0\) en el radio basal \(R_0(\theta, \phi)\) y la temperatura superficial \(T_s(\phi)\) en el radio máximo \(R(\theta, \phi)\).



**notación:**
*   \(r\): radio.
*   \(\theta\): longitud.
*   \(\phi\): latitud.
*   \(T_0\): temperatura basal.
*   \(R_0\): radio basal.
*   \(T_s\): temperatura superficial.
*   \(R\): radio máximo.


#### Porosidad superficial


$$
\phi(r) = \phi_1 \exp(-c P(r)/P_c)
$$

**presión de cierre (\(P_c\)), porosidad superficial (\(\phi_1\)) y densidad de grano (\(\rho_s\))** El coeficiente de profundidad \(c\) es una constante (\(\sim 6.15\)) y \(P(r)\) depende de la densidad aparente del material por encima del radio \(r\), la cual a su vez depende del perfil de porosidad y de la densidad de grano seleccionada.

#### Velocidades en el nucleo

$$
\frac{1}{V_P} = \frac{\phi}{V_f} + \frac{1 - \phi}{V_m}
$$

**\(V_P\) es la velocidad volumétrica de compresión, \(V_f\) es la velocidad del fluido a compresión, y \(V_m\) es la velocidad de la matriz a compresión.**
Adoptamos valores de \(V_m\) de 6500 ms\(^{-1}\) y 7600 ms\(^{-1}\) en línea con una composición basada en anortita y olivino del núcleo, respectivamente


**cualidades y propiedades físicas de las ondas sísmicas**:

---

### 1. Tiempos de viaje y retardos diferenciales (*Travel Times & Differential Moveouts*)
* **Propiedad:** El tiempo absoluto de llegada de las ondas y la **diferencia de tiempo entre distintas fases** (por ejemplo, entre la onda reflejada en la base del hielo $\mathrm{PeP}$ y sus múltiples, entre las ondas de cortante y compresionales, o entre la llegada directa $\mathrm{PFPFP}$ y sus ecos).
* **Información obtenida:** Permite determinar el **espesor de la corteza de hielo**, la **profundidad del océano global** y estimar la velocidad y radio del **núcleo rocoso**.

---

### 2. Amplitudes y atenuación anelástica (*Amplitudes & Attenuation*, $Q^{-1}$)
* **Propiedad:** La **amplitud del desplazamiento o aceleración** de cada fase y su tasa de decaimiento a lo largo de la distancia epicentral debido a la atenuación viscoelástica del hielo.
* **Información obtenida:** Revela la **estructura térmica del hielo** (el hielo caliente basal cercano a $273\,\text{K}$ atenúa con mayor fuerza) y la naturaleza de la frontera océano-núcleo (si es una interfaz nítida o una capa graduada/serpentinizada).

---

### 3. Ángulo de salida del rayo (*Takeoff Angle*)
* **Propiedad:** La inclinación del vector de propagación al salir de la fuente sísmica (rayos subhorizontales vs. rayos casi verticales o empinados).
* **Información obtenida:** Explica la detectabilidad de las señales: las fases con **ángulos de salida empinados** (como $\mathrm{PFPFP}$) escapan rápidamente de la capa de hielo basal atenuante en el polo sur y conservan amplitudes mayores en superficie que las ondas atrapadas horizontalmente en el hielo.

---

### 4. Periodicidad de las reverberaciones oceánicas ($\mathrm{P(FoF)}_N\mathrm{FoFP}$)
* **Propiedad:** El **intervalo de tiempo característico (entre 40 y 70 segundos)** con el que se repiten los ecos que rebotan entre la base del hielo y la superficie del núcleo.
* **Información obtenida:** Proporciona una medición directa del tiempo de ida y vuelta del sonido en la capa líquida, calculando el **grosor absoluto del océano** de forma independiente a la velocidad media global del cuerpo.

---

### 5. Polarización y movimiento tridimensional de la partícula
* **Propiedad:** La orientación del movimiento del suelo registrado en **tres componentes (3C)**.
* **Información obtenida:** Permite separar ondas compresionales ($P$) de ondas de cortante ($S$), determinar el **azimut hacia la fuente (*backazimuth*)** para ubicar sismos con una sola estación y descifrar la orientación del plano de falla.

---

### 6. Dispersión y ondas de superficie (Rayleigh, Crary y flexurales)
* **Propiedad:** La variación de la velocidad de fase en función de la frecuencia para las ondas canalizadas en la **guía de onda de la corteza helada** (*ice shell waveguide*).
* **Información obtenida:** Es fundamental para **ubicar la distancia epicentral** del sismo mediante ondas de superficie que dan múltiples vueltas al planeta ($R_1, R_2, \dots$) y para mapear la **topografía 2D/3D del espesor del hielo**.

---

### 7. Partición de energía según el mecanismo focal
* **Propiedad:** La distribución azimutal de la energía emitida por la fuente sísmica (monopolo radial $M_{rr}$, falla normal de extensión o falla de rumbo *strike-slip*).
* **Información obtenida:** Ayuda a identificar el **tipo de deformación tectónica** que reactiva las *Tiger Stripes* bajo el forzamiento cíclico de mareas de Saturno.
