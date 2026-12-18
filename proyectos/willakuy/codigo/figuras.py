"""Willakuy · esquema del sistema (diseño). Aún no hay resultados del modelo."""
import numpy as np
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

# ---------------------------------------------------------------------------------------
# Figuras con DATOS REALES: detecciones de calor VIIRS en Apurímac, 2013-2025
# (NASA VIIRS 375 m vía Global Forest Watch; ver datos/ y la hoja «Fuentes y método»).
# Una detección es un punto de calor visto por satélite, no necesariamente un incendio;
# las quemas pequeñas pueden no verse. Fechas agrupadas con fecha_peru (UTC-5).
import pandas as pd
from matplotlib.colors import LinearSegmentedColormap

RUTA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'datos', 'focos_viirs_apurimac_2013-2025.csv')
d = pd.read_csv(RUTA, encoding='utf-8-sig')
d['f'] = pd.to_datetime(d['fecha_peru']); d['anio'] = d.f.dt.year; d['mes'] = d.f.dt.month
FUENTE = "Fuente: NASA VIIRS 375 m (Global Forest Watch), 2013–2025. Detecciones de calor, no incendios confirmados."
MESES = ["Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago", "Sep", "Oct", "Nov", "Dic"]

# A · Distritos con más detecciones
top = d.distrito.value_counts().head(10)[::-1]
fig, ax = plt.subplots(figsize=(10, 5.4))
ax.barh(top.index, top.values, color=[COBRE if n == "Curahuasi" else (AZUL if n == "Huanipaca" else ARENA) for n in top.index], height=.66, zorder=3)
for i, v in enumerate(top.values): ax.text(v + 12, i, f"{v:,}", va="center", fontsize=10.5)
ax.grid(axis="y", visible=False); ax.set_xlim(0, top.max() * 1.12)
ax.set_title("Los diez distritos de Apurímac con más detecciones de calor", pad=14)
ax.set_xlabel("detecciones, 2013–2025")
fig.tight_layout(rect=(0, .04, 1, 1)); guardar(fig, "willakuy-5-distritos", FUENTE)

# B · Año a año: Curahuasi y Huanipaca
a = d[d.distrito.isin(["Curahuasi", "Huanipaca"])].groupby(["anio", "distrito"]).size().unstack(fill_value=0)
x = np.arange(len(a)); fig, ax = plt.subplots(figsize=(10, 5.2))
ax.bar(x - .2, a["Curahuasi"], .38, color=COBRE, label="Curahuasi", zorder=3)
ax.bar(x + .2, a["Huanipaca"], .38, color=AZUL, label="Huanipaca", zorder=3)
ax.set_xticks(x, a.index.astype(str), rotation=0, fontsize=9.5); ax.set_ylabel("detecciones por año")
for yr in (2022, 2019):
    i = list(a.index).index(yr); ax.text(i - .2, a.loc[yr, "Curahuasi"] + 6, str(a.loc[yr, "Curahuasi"]), ha="center", fontsize=10, color=COBRE, fontweight="bold")
ax.set_title("Un año puede ser muy distinto de otro", pad=14); ax.legend(loc="upper left")
fig.tight_layout(rect=(0, .04, 1, 1)); guardar(fig, "willakuy-6-anios", FUENTE)

# C · Estacionalidad: porcentaje de detecciones por mes
def pct(x): return x.mes.value_counts(normalize=True).reindex(range(1, 13), fill_value=0) * 100
ap, cu = pct(d), pct(d[d.distrito == "Curahuasi"])
fig, ax = plt.subplots(figsize=(10, 5.2)); xx = np.arange(12)
ax.bar(xx - .2, ap.values, .38, color=ARENA, label="Todo Apurímac", zorder=3)
ax.bar(xx + .2, cu.values, .38, color=COBRE, label="Curahuasi", zorder=3)
ax.set_xticks(xx, MESES); ax.set_ylabel("% de las detecciones del año"); ax.legend(loc="upper left")
ax.set_title("La época de fuego: de mitad de año a noviembre", pad=14)
fig.tight_layout(rect=(0, .04, 1, 1)); guardar(fig, "willakuy-7-estacion", FUENTE)

# D · Mapa de calor año × mes en Curahuasi
c = d[d.distrito == "Curahuasi"]; m = c.groupby(["anio", "mes"]).size().unstack(fill_value=0).reindex(columns=range(1, 13), fill_value=0)
fig, ax = plt.subplots(figsize=(10, 5.6))
cm = LinearSegmentedColormap.from_list("w", ["#faf6ee", "#e9c9a7", COBRE, "#5a2410"])
ax.imshow(m.values, cmap=cm, aspect="auto"); ax.grid(False)
ax.set_xticks(range(12), MESES); ax.set_yticks(range(len(m)), m.index.astype(str))
for i in range(m.shape[0]):
    for j in range(12):
        v = m.values[i, j]
        if v >= 20: ax.text(j, i, str(v), ha="center", va="center", fontsize=8.5, color="white" if v > 60 else INK)
for s_ in ax.spines.values(): s_.set_visible(False)
ax.set_title("Curahuasi: detecciones por mes y por año", pad=14)
fig.tight_layout(rect=(0, .04, 1, 1)); guardar(fig, "willakuy-8-mapa-calor", FUENTE)
