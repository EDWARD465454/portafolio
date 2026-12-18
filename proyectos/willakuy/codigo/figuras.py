"""Willakuy · esquema del sistema (diseño). Aún no hay resultados del modelo."""
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'comun'))
from estilo import *

aplicar()

# 1 · Cómo funciona: del dato al aviso -------------------------------------------------
fig, ax = plt.subplots(figsize=(11, 4.9))
ax.set_xlim(0, 100); ax.set_ylim(0, 46); ax.axis("off"); ax.grid(False)
cajas = [
    (1, "1 · Datos", "clima · focos de calor\nvegetación · historial\nde quemas", AZUL),
    (21, "2 · Base", "limpieza y unión\npor distrito y semana\n(pandas)", AZUL),
    (41, "3 · Modelo", "riesgo semanal\nbajo · medio · alto\n(scikit-learn)", COBRE),
    (61, "4 · Aviso", "mensaje corto en\ncastellano y quechua", VERDE),
    (81, "5 · Familias", "SMS · WhatsApp\n· radio en\nCurahuasi", VERDE),
]
for x, t, d, c in cajas:
    ax.add_patch(FancyBboxPatch((x, 10), 17.5, 26, boxstyle="round,pad=0.3,rounding_size=1.4",
                                fc="white", ec=c, lw=2))
    ax.add_patch(FancyBboxPatch((x, 30), 17.5, 6, boxstyle="round,pad=0.3,rounding_size=1.4",
                                fc=c, ec=c, lw=2))
    ax.text(x + 8.75, 33, t, ha="center", va="center", color="white", fontweight="bold", fontsize=11)
    ax.text(x + 8.75, 20, d, ha="center", va="center", color=INK, fontsize=9.6, linespacing=1.5)
for x in (18.8, 38.8, 58.8, 78.8):
    ax.add_patch(FancyArrowPatch((x, 23), (x + 2.2, 23), arrowstyle="-|>", mutation_scale=16, color=GRIS, lw=1.8))
ax.text(1, 3.2, "Herramientas:  Python · pandas · geopandas · scikit-learn · matplotlib",
        fontsize=10, color=GRIS)
ax.text(1, 44, "De los datos abiertos al aviso semanal", fontsize=13, fontweight="bold")
guardar(fig, "willakuy-1-flujo", "Esquema de diseño del sistema Willakuy.")
