"""Willakuy · figuras del prototipo. DATOS SINTÉTICOS DE EJEMPLO (semilla fija):
sirven para mostrar la metodología; se reemplazan por la base real cuando esté lista."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from matplotlib.colors import ListedColormap, BoundaryNorm
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'comun'))
from estilo import *

aplicar()
rng = np.random.default_rng(2026)
NOTA = "Datos sintéticos de ejemplo del prototipo Willakuy (semilla 2026). No son resultados."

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
ax.text(1, 3.2, "Herramientas previstas:  Python · pandas · geopandas · scikit-learn · matplotlib",
        fontsize=10, color=GRIS)
ax.text(1, 44, "De los datos abiertos al aviso semanal", fontsize=13, fontweight="bold")
guardar(fig, "willakuy-1-flujo", "Esquema de diseño del sistema Willakuy.")

# 2 · Estacionalidad del riesgo ----------------------------------------------------------
meses = ["Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago", "Sep", "Oct", "Nov", "Dic"]
base = np.array([8, 7, 8, 14, 28, 46, 62, 78, 82, 60, 26, 12], float)
anios = [base * rng.uniform(.8, 1.2) + rng.normal(0, 4, 12) for _ in range(5)]
anios = np.clip(anios, 0, None)
med = np.median(anios, axis=0)
fig, ax = plt.subplots(figsize=(10, 5.1))
colores = [COBRE if v >= 55 else (ORO if v >= 25 else AZUL) for v in med]
ax.bar(meses, med, color=colores, width=.68, zorder=3)
for a in anios:
    ax.plot(meses, a, color=INK, alpha=.22, lw=1, zorder=4)
ax.scatter(meses, anios.max(0), s=14, color=INK, zorder=5, label="máximo de 5 temporadas")
ax.axhspan(55, 100, color=COBRE, alpha=.07, zorder=1)
ax.text(11.4, 96, "zona de riesgo alto", ha="right", color=COBRE, fontsize=9.5)
ax.set_title("¿Cuándo sube el riesgo de incendio?", pad=30); ax.set(ylabel="índice de riesgo (0–100)", ylim=(0, 100))
ax.text(0, 1.035, "Mediana mensual de 5 temporadas simuladas; la época seca concentra el riesgo", transform=ax.transAxes,
        fontsize=9.6, color=GRIS)
ax.legend(loc="upper left")
guardar(fig, "willakuy-2-estacionalidad", NOTA)

# 3 · Calendario de semáforos --------------------------------------------------------------
semanas = np.arange(52)
est = np.interp(semanas, np.linspace(0, 51, 12), med)
mat = np.array([np.clip(est * rng.uniform(.75, 1.25, 52) + rng.normal(0, 6, 52), 0, 100) for _ in range(6)])
nivel = np.digitize(mat, [33, 60])
cmap = ListedColormap([VERDE, ORO, COBRE]); norm = BoundaryNorm([-.5, .5, 1.5, 2.5], 3)
fig, ax = plt.subplots(figsize=(11, 4.2))
ax.imshow(nivel, cmap=cmap, norm=norm, aspect="auto"); ax.grid(False)
ax.set_xticks(np.linspace(2, 50, 12), meses); ax.set_yticks(range(6), [f"Temporada {y}" for y in range(2020, 2026)])
ax.set_xticks(np.arange(-.5, 52, 1), minor=True); ax.set_yticks(np.arange(-.5, 6, 1), minor=True)
ax.grid(which="minor", color="white", lw=1.4); ax.tick_params(which="minor", length=0, labelcolor="none")
for s in ax.spines.values(): s.set_visible(False)
ax.set_title("El aviso semanal: un semáforo por semana")
from matplotlib.patches import Patch
ax.legend(handles=[Patch(color=VERDE, label="riesgo bajo"), Patch(color=ORO, label="riesgo medio"),
                   Patch(color=COBRE, label="riesgo alto")], loc="upper center", bbox_to_anchor=(.5, -.1), ncol=3)
guardar(fig, "willakuy-3-semaforo", NOTA)

# 4 · Evaluación del modelo ---------------------------------------------------------------------
n = 800
y = rng.random(n) < .22
score = np.where(y, rng.beta(4.2, 2.3, n), rng.beta(2.0, 4.6, n))
ts = np.linspace(0, 1, 201)
tpr = np.array([(score[y] >= t).mean() for t in ts]); fpr = np.array([(score[~y] >= t).mean() for t in ts])
auc = np.trapezoid(tpr[::-1], fpr[::-1])
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4.8), gridspec_kw={"width_ratios": [1, 1.1]})
a1.plot(fpr, tpr, color=COBRE, lw=2.6); a1.fill_between(fpr, tpr, alpha=.12, color=COBRE)
a1.plot([0, 1], [0, 1], "--", color=GRIS, lw=1)
a1.set(title=f"¿Distingue semanas de riesgo? (AUC = {auc:.2f})", xlabel="falsas alarmas", ylabel="alertas acertadas")
a1.set_aspect("equal")
vars_ = ["Lluvia de 30 días", "Humedad del aire", "Temperatura máxima", "Focos de calor previos", "Cobertura vegetal"]
imp = np.sort(rng.dirichlet([6, 4, 3, 5, 2]))[::-1] * 100
a2.barh(vars_[::-1], imp[::-1], color=[AZUL] * 4 + [COBRE], height=.62, zorder=3)
for i, v in enumerate(imp[::-1]): a2.text(v + .6, i, f"{v:.0f} %", va="center", fontsize=9.5)
a2.set(title="¿Qué variables pesan más?", xlabel="importancia relativa (%)", xlim=(0, imp.max() + 8))
a2.grid(axis="y", visible=False)
fig.tight_layout(w_pad=3)
guardar(fig, "willakuy-4-modelo", NOTA)
