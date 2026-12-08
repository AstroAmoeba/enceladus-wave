"""Plantilla TauP para explorar tiempos de viaje de ondas P y S.

Esta plantilla usa iasp91, un modelo terrestre incluido en ObsPy, únicamente
para mostrar el flujo de cálculo y generar una curva de referencia. Sus
resultados no representan tiempos de viaje en Encélado. Los modelos .bm del
proyecto son de AxiSEM y no se pueden cargar directamente con TauPyModel.
"""

import csv
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from obspy.taup import TauPyModel


ROOT = Path(__file__).resolve().parent.parent
MODEL_NAME = "iasp91"
SOURCE_DEPTH_KM = 5.0
DISTANCES_DEG = np.arange(5.0, 101.0, 5.0)
PHASES = ("P", "S")
OUTPUT_CSV = ROOT / "Figuras" / "taup_referencia.csv"
OUTPUT_PLOT = ROOT / "Figuras" / "taup_referencia.png"


def calcular_arribos() -> list[dict[str, float | str]]:
    """Calcula los tiempos de las fases seleccionadas para varias distancias."""
    model = TauPyModel(model=MODEL_NAME)
    rows = []

    for distance_deg in DISTANCES_DEG:
        arrivals = model.get_travel_times(
            source_depth_in_km=SOURCE_DEPTH_KM,
            distance_in_degree=float(distance_deg),
            phase_list=list(PHASES),
        )
        for arrival in arrivals:
            rows.append(
                {
                    "distancia_deg": float(distance_deg),
                    "fase": arrival.name,
                    "tiempo_s": float(arrival.time),
                }
            )

    if not rows:
        raise RuntimeError(
            "TauP no encontró arribos. Revisa las fases y distancias configuradas."
        )
    return rows


def guardar_csv(rows: list[dict[str, float | str]]) -> None:
    """Guarda la tabla de arribos en la carpeta Figuras del proyecto."""
    OUTPUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT_CSV.open("w", newline="", encoding="utf-8") as output_file:
        writer = csv.DictWriter(
            output_file,
            fieldnames=("distancia_deg", "fase", "tiempo_s"),
        )
        writer.writeheader()
        writer.writerows(rows)


def guardar_grafica(rows: list[dict[str, float | str]]) -> None:
    """Grafica los tiempos calculados para cada fase."""
    figure, axis = plt.subplots(figsize=(8, 5))

    for phase in PHASES:
        phase_rows = [row for row in rows if row["fase"] == phase]
        axis.plot(
            [row["distancia_deg"] for row in phase_rows],
            [row["tiempo_s"] for row in phase_rows],
            marker="o",
            label=phase,
        )

    axis.set(
        title=f"Tiempos de viaje de referencia ({MODEL_NAME})",
        xlabel="Distancia epicentral (grados)",
        ylabel="Tiempo de viaje (s)",
    )
    axis.grid(True, alpha=0.3)
    axis.legend(title="Fase")
    figure.tight_layout()
    OUTPUT_PLOT.parent.mkdir(parents=True, exist_ok=True)
    figure.savefig(OUTPUT_PLOT, dpi=200)
    plt.close(figure)


def main() -> None:
    rows = calcular_arribos()
    guardar_csv(rows)
    guardar_grafica(rows)
    print(
        "Demostración con iasp91 (modelo terrestre; no representa "
        "tiempos de viaje de Encélado)."
    )
    print(f"Tabla guardada en: {OUTPUT_CSV}")
    print(f"Gráfica guardada en: {OUTPUT_PLOT}")


if __name__ == "__main__":
    main()
