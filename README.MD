# Propagación de ondas elásticas en la capa de hielo de Encelado

Proyecto que busca caracterizar el efecto de la heterogeneidad de espesor y temperatura de la capa de hielo de Encelado y la estructura del núcleo sobre la propagación de ondas elásticas P y S, mediante análisis teórico de reflexión/transmisión y tiempos de viaje a partir del trabajo de Dapré, K., & Irving, J. C. E. (2024,2025)

## Estado

desafortunado :c

## Estructura

- `docs/` — Documento principal del proyecto (main) y material de consulta: conceptos, glosario y ecuaciones.
- `Data/` — Modelos 1D de AxiSEM en formato `.bm`: `LayeredCore`, `SingleCore` y `ThickIce`.
- `Fuentes/` — Bibliografía, artículos de Dapré e Irving y enlaces a repositorios y datos suplementarios.
- `Figuras/` — Ilustraciones del proyecto, incluida la zona de aterrizaje propuesta y la deformación gravitacional.
- `src/` — Scripts de Python para generar figuras y explorar la deformación gravitacional, la zona de aterrizaje y TauP. `taup_encelado.py` incluye una plantilla demostrativa con `iasp91` (no es un modelo de Encélado)
- `meta/` — Propuesta del proyecto y lista de tareas.
- `requirements.txt` — Dependencias de Python para el entorno de trabajo.

## Instalación


```
git clone https://github.com/AstroAmoeba/enceladus-wave
cd encelado-sismologia
pip install -r requirements.txt
```
