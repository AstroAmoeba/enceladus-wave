### Conceptos Fundamentales de Medios Deformables y Sismología para el proyecto.

**1. Ecuación de Onda Elástica y Ecuación de Navier-Lamé**
El punto de partida de todo. Ambos artículos asumen un medio elástico, isótropo y lineal. La ecuación de movimiento que gobierna la propagación de ondas sísmicas es la ecuación de Navier-Lamé. De ella se derivan las velocidades de las ondas de cuerpo: **ondas P** (compresionales) y **ondas S** (de corte). La relación entre estas velocidades y los parámetros de Lamé (\(\lambda\), \(\mu\)) y la densidad (\(\rho\)) es esencial para entender los perfiles de velocidad que los autores construyen .

**2. Reología y Atenuación (Viscoelasticidad)**
Un concepto crucial que diferencia a los medios reales de los ideales. La **atenuación** (medida por el factor de calidad **Q**) describe cómo la energía de la onda se disipa, principalmente por fricción interna. En el artículo de 2024, la atenuación en el hielo es un tema central; demuestran que un escenario de **alta atenuación** en la capa de hielo, lejos de ser un problema, puede ayudar a "limpiar" los sismogramas de señales no deseadas y resaltar las fases que provienen del núcleo . La dependencia de Q con la temperatura es clave para modelar el hielo de Encelado.

**3. Propagación de Ondas en Medios Estratificados (Reflexión y Transmisión)**
Cuando una onda incide en una interfaz (como la que separa el hielo del océano), parte de su energía se refleja y parte se transmite. Esto está controlado por el contraste de **impedancia acústica** (\(Z = \rho V\)) entre ambos medios. Los artículos se refieren constantemente a fases como **PeP** (onda P reflejada en la base del hielo) o **PFPFP** (onda P que atraviesa el océano, se refleja en el núcleo y vuelve). Para entender estas fases, necesitas comprender los coeficientes de reflexión y transmisión, y conceptos como el ángulo crítico y las ondas convertidas (P a S o viceversa).

**4. Aproximación de Rayos vs. Campo de Onda Completo (Full-Waveform)**
Esta es una de las dicotomías metodológicas más importantes de los artículos.
*   **Teoría de Rayos (ej. TauP):** Aproximación de alta frecuencia que trata la energía sísmica como rayos que viajan en línea recta en medios homogéneos o con trayectorias curvas en medios heterogéneos. Es útil para calcular **tiempos de viaje** de forma rápida. El artículo de 2024 usa TauP para esto .
*   **Modelado de Campo de Onda Completo (ej. AxiSEM/AxiSEM3D):** Resuelve numéricamente la ecuación de onda completa. Esto no solo proporciona tiempos de viaje, sino también **amplitudes, formas de onda e interferencias** entre fases, que son cruciales para la detectabilidad de señales débiles. El artículo de 2025 usa AxiSEM3D para modelar la complejidad 3D .

**5. Heterogeneidad y Modelos 1D, 2D y 3D**
*   **Modelo 1D:** Asume que las propiedades (velocidad, densidad) solo varían con la profundidad (o radio). Es una simplificación útil para un análisis inicial, como en el artículo de 2024.
*   **Modelo 3D:** El artículo de 2025 demuestra que la capa de hielo de Encelado es **fuertemente heterogénea** en 3D (más gruesa en el ecuador, más delgada en los polos). Esta variación lateral (con latitud y longitud) afecta los tiempos de arribo y las amplitudes. Por ejemplo, una estación en el ecuador "ve" un hielo más grueso y lento que una en el polo, retrasando las llegadas .

**6. Función Fuente y Momento Sísmico**
Los sismos no son ondas espontáneas; tienen un origen. Los autores modelan la fuente sísmica como un **monopolo** (\(M_{rr}\)) ubicado a ~5 km de profundidad, con un **momento sísmico** (\(M_0\)) de \(10^{13}\) Nm (equivalente a una magnitud \(M_w \sim 2.6\)) . Este es un concepto de la teoría de la fuente sísmica: cómo una fractura o explosión en el interior de un medio genera el campo de ondas que luego se propaga.

### 🔗 Conexión Directa DMD

| Concepto del Curso | Aplicación en los Artículos Dapré & Irving |
| :--- | :--- |
| **Elasticidad Lineal** | Base para derivar las velocidades de onda P y S (\(V_p\), \(V_s\)) a partir de los módulos elásticos (\(\lambda\), \(\mu\)) y la densidad. |
| **Ecuación de Onda** | Es la ecuación fundamental que resuelven numéricamente (AxiSEM) o de forma aproximada (rayos) para obtener los sismogramas. |
| **Viscoelasticidad / Reología** | La atenuación (\(Q^{-1}\)) modela la disipación de energía. Depende de la temperatura y afecta las amplitudes observables. |
| **Medios Porosos** | El artículo de 2024 modela el núcleo con **porosidad** variable (usando la ecuación de Wyllie para las velocidades), lo cual es un tema de medios porosos. |
| **Termoelasticidad** | El perfil de temperatura en la capa de hielo (conductivo) se usa para calcular las velocidades sísmicas, ya que \(V\) depende de \(T\). |
| **Esfuerzos y Deformaciones** | El forzamiento de marea de Saturno genera **esfuerzos tidales** que reactivan las fracturas (TSF), actuando como la fuente sísmica. |

### 💡 Para tu Proyecto

Tu enfoque en la **heterogeneidad de espesor y temperatura** encaja perfectamente con la narrativa de ambos artículos. El artículo de 2025 es tu referencia principal para justificar *por qué* la heterogeneidad 3D importa (los desfases de tiempo pueden ser malinterpretados como estructura del núcleo) . El artículo de 2024 te da las herramientas y la base de los modelos 1D (perfiles de velocidad, coeficientes de reflexión, tiempos de viaje) que puedes usar como punto de partida para tu análisis teórico .
