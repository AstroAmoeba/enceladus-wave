from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation, PillowWriter


def main():
	output = Path(__file__).resolve().parent.parent / "Figuras" / "zona_aterrizaje_encelado.png"
	output.parent.mkdir(parents=True, exist_ok=True)

	fig, ax = plt.subplots(figsize=(8, 8), subplot_kw={"projection": "polar"})
	fig.patch.set_facecolor("#000000")
	ax.set_facecolor("#000000")
	ax.set_theta_zero_location("N")
	ax.set_theta_direction(-1)
	ax.set_ylim(0, 90)

	franja = ax.bar(0, 10, width=2 * np.pi, bottom=20, color="#57d7d0", alpha=0.75, linewidth=0)[0]
	angles = np.linspace(0, 2 * np.pi, 721)
	for distance in (20, 30):
		ax.plot(angles, np.full_like(angles, distance), color="#b4fff3", linewidth=1.3)

	ax.set_thetagrids([0, 90, 180, 270], ["0°", "90° E", "180°", "90° O"], color="#c4d2d7")
	ax.set_rgrids([20, 30, 60, 90], ["20°", "30°", "60°", "90°"], angle=135, color="#e5f1f0")
	ax.grid(color="#82959e", alpha=0.3, linewidth=0.7)
	ax.spines["polar"].set_color("#82959e")
	ax.scatter(0, 0, s=35, color="white", zorder=5)
	ax.annotate("Polo Sur", xy=(0, 0), xytext=(12, -14), textcoords="offset points", color="white", fontsize=10)

	fig.suptitle("Zona de aterrizaje del Orbilander", color="white", fontsize=18, fontweight="bold", y=0.97)
	fig.text(0.5, 0.92, "Encélado | vista polar del hemisferio sur", color="#aabdc4", ha="center", fontsize=11)
	fig.text(0.5, 0.065, "Franja objetivo: 20°–30° desde el Polo Sur", color="#b4fff3", ha="center", fontsize=12)
	fig.text(0.5, 0.035, "Latitudes: 70° S–60° S  |  Vista esquemática", color="#aabdc4", ha="center", fontsize=10)
	fig.subplots_adjust(left=0.12, right=0.88, bottom=0.14, top=0.85)
	fig.savefig(output, dpi=300, facecolor=fig.get_facecolor())

	def animar(frame):
		franja.set_alpha(0.6 + 0.2 * np.cos(2 * np.pi * frame / 40))
		return (franja,)

	gif_output = output.with_suffix(".gif")
	animacion = FuncAnimation(fig, animar, frames=40, interval=100, blit=True)
	animacion.save(gif_output, writer=PillowWriter(fps=10), dpi=110)
	plt.close(fig)
	print(f"Figura guardada en: {output}")
	print(f"Animación guardada en: {gif_output}")


if __name__ == "__main__":
	main()
