"""Puente Salud Grau · figuras del DISEÑO del piloto (Aspire Leaders Program, 2026).
Las metas son metas de diseño, no resultados: el piloto aún no se ejecutó."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'comun'))
from estilo import *

aplicar()
NOTA = "Diseño del piloto Puente Salud Grau (Aspire Leaders Program, 2026). Metas de diseño, no resultados."

# 1 · Recorrido de la familia: dónde se pierde y cómo ayuda el piloto --------------------
fig, ax = plt.subplots(figsize=(11, 4.9)); ax.axis("off"); ax.grid(False)
ax.set_xlim(0, 100); ax.set_ylim(0, 50)
pasos = [("Orientación", "¿A dónde voy y\nqué documentos llevo?", "Sesiones y guías\nen español y quechua"),
         ("Preparación", "Trámites y citas\nque se olvidan", "Lista de verificación\ny recordatorios"),
         ("Transporte", "Llegar al establecimiento\ncuesta tiempo y dinero", "Ayuda para organizar\nel traslado"),
         ("Seguimiento", "Nadie registra si\nla familia asistió", "Llamada y registro\nde dificultades")]
ax.text(0, 47.5, "El recorrido de una familia hasta la consulta especializada", fontsize=12.5, fontweight="bold")
for i, (t, barrera, ayuda) in enumerate(pasos):
    x = 1 + i * 24.5
    ax.add_patch(FancyBboxPatch((x, 33), 21, 7, boxstyle="round,pad=0.2,rounding_size=1.2", fc=AZUL, ec=AZUL))
    ax.text(x + 10.5, 36.5, f"{i+1} · {t}", ha="center", va="center", color="white", fontweight="bold", fontsize=11)
    ax.add_patch(FancyBboxPatch((x, 19), 21, 11, boxstyle="round,pad=0.2,rounding_size=1.2", fc="#f6ebe4", ec=COBRE, lw=1.6))
    ax.text(x + 10.5, 24.5, barrera, ha="center", va="center", fontsize=9.4, color=INK, linespacing=1.45)
    ax.add_patch(FancyBboxPatch((x, 4), 21, 11, boxstyle="round,pad=0.2,rounding_size=1.2", fc="#e6efe9", ec=VERDE, lw=1.6))
    ax.text(x + 10.5, 9.5, ayuda, ha="center", va="center", fontsize=9.4, color=INK, linespacing=1.45)
    if i < 3: ax.annotate("", (x + 23.6, 36.5), (x + 21.4, 36.5), arrowprops=dict(arrowstyle="-|>", color=GRIS, lw=1.6))
ax.text(0, 31.1, "Dificultad", fontsize=8.8, color=COBRE, fontweight="bold")
ax.text(0, 16.1, "Qué hace el piloto", fontsize=8.8, color=VERDE, fontweight="bold")
guardar(fig, "grau-1-recorrido", NOTA)

# 2 · Calendario del piloto (Gantt) ------------------------------------------------------
act = [("Línea de base", [(0, 1)], AZUL), ("Orientación y preparación", [(0, 12)], VERDE), ("Transporte", [(0, 12)], VERDE),
       ("Seguimiento semanal", [(1, 11)], COBRE), ("Resumen mensual", [(3, 1), (7, 1), (11, 1)], ORO), ("Evaluación final", [(11, 1)], AZUL)]
fig, ax = plt.subplots(figsize=(11, 4.2))
for i, (n, tr, c) in enumerate(act):
    for ini, dur in tr: ax.barh(i, dur, left=ini, height=.56, color=c)
ax.set_yticks(range(len(act)), [a[0] for a in act]); ax.invert_yaxis()
ax.set_xticks([2, 6, 10], ["Mes 1", "Mes 2", "Mes 3"]); ax.set_xlim(0, 12)
ax.grid(visible=False); ax.set_title("Calendario del piloto: 3 meses (12 semanas)")
for x in (4, 8): ax.axvline(x, color=ARENA, lw=1, ls=(0, (4, 3)))
fig.tight_layout(rect=(0, .05, 1, 1)); guardar(fig, "grau-2-calendario", NOTA)

# 3 · Metas del diseño (bullet chart) ------------------------------------------------------
m = [("Asistencia a las citas", 70), ("Comprensión de documentos,\nlugar y pasos", 80), ("Satisfacción con\nel acompañamiento", 80)]
fig, ax = plt.subplots(figsize=(11, 3.9))
for i, (n, v) in enumerate(m):
    ax.barh(i, 100, color="#ece6d8", height=.55); ax.barh(i, v, color=VERDE, height=.55)
    ax.text(v - 1.5, i, f"meta ≥ {v} %", ha="right", va="center", color="white", fontweight="bold")
ax.set_yticks(range(3), [x[0] for x in m]); ax.invert_yaxis(); ax.set_xlim(0, 100)
ax.set_xticks([0, 25, 50, 75, 100], ["0 %", "25 %", "50 %", "75 %", "100 %"]); ax.grid(axis="y", visible=False)
ax.set_title("Qué consideraría éxito: metas para las ~30 familias del piloto")
fig.tight_layout(rect=(0, .05, 1, 1)); guardar(fig, "grau-3-metas", NOTA)
