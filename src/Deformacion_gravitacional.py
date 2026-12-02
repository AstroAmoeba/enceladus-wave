"""Orbita eliptica y representacion ilustrativa de la deformacion de marea."""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Circle, Ellipse, FancyArrowPatch


G = 6.67430e-11  # m^3 kg^-1 s^-2
MASA_PLANETA = 5.972e24  # kg
MASA_LUNA = 7.342e22  # kg
SEMIEJE_MAYOR = 384_400.0  # km
EXCENTRICIDAD = 0.5  # Exagerada para visualizar los cambios.
FOTOGRAMAS = 360


def calcular_orbita():
	"""Devuelve posiciones equiespaciadas en tiempo mediante la ecuacion de Kepler."""
	anomalia_media = np.linspace(0, 2 * np.pi, FOTOGRAMAS, endpoint=False)
	anomalia_excentrica = anomalia_media.copy()
	for _ in range(10):
		anomalia_excentrica -= (
			anomalia_excentrica
			- EXCENTRICIDAD * np.sin(anomalia_excentrica)
			- anomalia_media
		) / (1 - EXCENTRICIDAD * np.cos(anomalia_excentrica))

	posicion_x = SEMIEJE_MAYOR * (np.cos(anomalia_excentrica) - EXCENTRICIDAD)
	posicion_y = (
		SEMIEJE_MAYOR
		* np.sqrt(1 - EXCENTRICIDAD**2)
		* np.sin(anomalia_excentrica)
	)
	return posicion_x, posicion_y


def fuerza_gravitacional(distancia_km):
	"""Magnitud de la fuerza de atraccion en newtons."""
	return G * MASA_PLANETA * MASA_LUNA / (distancia_km * 1000) ** 2


def crear_animacion():
	posicion_x, posicion_y = calcular_orbita()
	distancias = np.hypot(posicion_x, posicion_y)
	fuerzas = fuerza_gravitacional(distancias)
	distancia_minima = SEMIEJE_MAYOR * (1 - EXCENTRICIDAD)
	distancia_maxima = SEMIEJE_MAYOR * (1 + EXCENTRICIDAD)

	figura, (eje_orbita, eje_fuerza) = plt.subplots(
		1, 2, figsize=(12, 6), facecolor="black", gridspec_kw={"width_ratios": [1.35, 1]}
	)
	figura.suptitle("Gravedad y deformacion de marea", fontsize=16, color="white")
	figura.text(
		0.5,
		0.02,
		"Órbita, tamaños y deformación exagerados; deformación ilustrativa, no a escala.",
		ha="center",
		fontsize=9,
		color="white",
	)

	eje_orbita.plot(posicion_x, posicion_y, "--", color="0.7", linewidth=1)
	eje_orbita.add_patch(Circle((0, 0), 30_000, color="steelblue", label="Planeta"))
	luna = Ellipse((posicion_x[0], posicion_y[0]), 44_000, 44_000, color="darkorange")
	eje_orbita.add_patch(luna)
	flecha = FancyArrowPatch((0, 0), (0, 0), arrowstyle="-|>", mutation_scale=15, color="#ff6673")
	eje_orbita.add_patch(flecha)
	eje_orbita.set_aspect("equal")
	eje_orbita.set_xlim(-650_000, 300_000)
	eje_orbita.set_ylim(-450_000, 450_000)
	eje_orbita.set_xlabel("Distancia horizontal (km)")
	eje_orbita.set_ylabel("Distancia vertical (km)")
	eje_orbita.set_title("Orbita y fuerza sobre la luna")
	eje_orbita.grid(alpha=0.2)
	lectura = eje_orbita.text(0.03, 0.97, "", transform=eje_orbita.transAxes, va="top", color="white")

	distancias_grafica = np.linspace(distancia_minima, distancia_maxima, 300)
	eje_fuerza.plot(distancias_grafica, fuerza_gravitacional(distancias_grafica) / 1e20, color="#ff6673")
	punto, = eje_fuerza.plot([], [], "o", color="darkorange", markersize=8)
	eje_fuerza.set_xlim(distancia_minima, distancia_maxima)
	eje_fuerza.set_ylim(0, fuerza_gravitacional(distancia_minima) / 1e20 * 1.1)
	eje_fuerza.set_xlabel("Distancia entre centros (km)")
	eje_fuerza.set_ylabel("Fuerza gravitacional ($10^{20}$ N)")
	eje_fuerza.set_title("Magnitud de la fuerza")
	eje_fuerza.grid(alpha=0.2)

	for eje in (eje_orbita, eje_fuerza):
		eje.set_facecolor("black")
		eje.tick_params(colors="white")
		eje.xaxis.label.set_color("white")
		eje.yaxis.label.set_color("white")
		eje.title.set_color("white")
		eje.xaxis.get_offset_text().set_color("white")
		eje.yaxis.get_offset_text().set_color("white")
		for borde in eje.spines.values():
			borde.set_color("white")

	def actualizar(fotograma):
		x = posicion_x[fotograma]
		y = posicion_y[fotograma]
		distancia = distancias[fotograma]
		fuerza = fuerzas[fotograma]
		estiramiento = 1 + 0.35 * (distancia_minima / distancia) ** 3
		luna.center = (x, y)
		luna.width = 44_000 * estiramiento
		luna.height = 44_000 / estiramiento
		luna.angle = np.degrees(np.arctan2(y, x))
		direccion = np.array([x, y]) / distancia
		inicio = np.array([x, y]) - direccion * (luna.width / 2 + 5_000)
		longitud_flecha = 20_000 + 65_000 * fuerza / fuerzas.max()
		flecha.set_positions(inicio, inicio - direccion * longitud_flecha)
		punto.set_data([distancia], [fuerza / 1e20])
		lectura.set_text(f"Distancia: {distancia:,.0f} km\nFuerza: {fuerza:.2e} N")
		return luna, flecha, punto, lectura

	figura.tight_layout(rect=(0, 0.05, 1, 0.95))
	animacion = FuncAnimation(
		figura, actualizar, frames=FOTOGRAMAS, interval=40, blit=True
	)
	return figura, animacion


if __name__ == "__main__":
	figura, animacion = crear_animacion()
	plt.show()
