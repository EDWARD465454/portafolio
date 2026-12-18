"""Mentoría PRONABEC · figuras con las cifras del certificado: 70 sesiones, 3 h en promedio, 210 h."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'comun'))
from estilo import *

aplicar()
NOTA = "Cifras de mi constancia de voluntariado PRONABEC (Talentos en Acción, 2025): 70 sesiones · 3 h promedio · 210 h."

# 1 · Waffle: 70 sesiones de 3 horas ---------------------------------------------------------
fig, ax = plt.subplots(figsize=(11, 4.4)); ax.axis("off"); ax.grid(False)
for k in range(70):
    r, c = divmod(k, 14)
    ax.add_patch(FancyBboxPatch((c * 1.12, -r * 1.12), .9, .9, boxstyle="round,pad=0,rounding_size=.15", fc=COBRE if k % 5 == 4 else AZUL, ec="none"))
ax.set_xlim(-.2, 24); ax.set_ylim(-5.8, 1.3); ax.set_aspect("equal")
ax.text(0, 1.1, "70 sesiones de mentoría", fontsize=12.5, fontweight="bold", va="bottom")
ax.text(16.6, -.6, "210", fontsize=50, fontweight="bold", color=COBRE, va="center")
ax.text(16.6, -2.3, "horas de acompañamiento", fontsize=11.5, color=INK)
ax.text(16.6, -3.4, "70 sesiones × 3 h en promedio", fontsize=10, color=GRIS)
ax.text(0, -5.7, "Cada cuadro es una sesión; en cobre, cada quinta sesión.", fontsize=9, color=GRIS)
guardar(fig, "pronabec-1-sesiones", NOTA)

# 2 · Horas acumuladas (lineal por promedio) ------------------------------------------------
fig, ax = plt.subplots(figsize=(11, 4.0))
s = np.arange(0, 71)
ax.fill_between(s, s * 3, color=AZUL, alpha=.12); ax.plot(s, s * 3, color=AZUL, lw=2.6)
for x in (10, 30, 50, 70): ax.scatter(x, x * 3, color=COBRE, zorder=3); ax.annotate(f"{x * 3} h", (x, x * 3), xytext=(-8, 9), textcoords="offset points", ha="right", color=COBRE, fontweight="bold")
ax.set_xlabel("Sesión número"); ax.set_ylabel("Horas acumuladas"); ax.set_xlim(0, 71); ax.set_ylim(0, 230)
ax.set_title("Horas acumuladas, usando el promedio de 3 h por sesión")
fig.tight_layout(rect=(0, .05, 1, 1)); guardar(fig, "pronabec-2-horas", NOTA + " Curva por promedio.")

# 3 · Las tres acciones del rol (según la constancia) -----------------------------------------
fig, ax = plt.subplots(figsize=(11, 3.8)); ax.axis("off"); ax.grid(False); ax.set_xlim(0, 100); ax.set_ylim(0, 36)
ax.text(0, 34, "Mi rol: Talento Guía Académico (línea de mentoría entre pares)", fontsize=12.5, fontweight="bold")
acc = [("1 · Identificar", "las necesidades de\nlos becarios que acompaño", AZUL),
       ("2 · Planificar", "actividades de mentoría con\nreuniones mensuales, reportadas\ncon evidencias", VERDE),
       ("3 · Alertar", "reportar a tiempo las\nsituaciones que requieren\natención", COBRE)]
for i, (t, d, c) in enumerate(acc):
    x = 1 + i * 33
    ax.add_patch(FancyBboxPatch((x, 5), 30, 22, boxstyle="round,pad=0.2,rounding_size=1.4", fc="white", ec=c, lw=2))
    ax.add_patch(FancyBboxPatch((x, 21), 30, 6, boxstyle="round,pad=0.2,rounding_size=1.4", fc=c, ec=c))
    ax.text(x + 15, 24, t, ha="center", va="center", color="white", fontweight="bold", fontsize=11.5)
    ax.text(x + 15, 13, d, ha="center", va="center", fontsize=10, linespacing=1.5)
guardar(fig, "pronabec-3-rol", NOTA)
