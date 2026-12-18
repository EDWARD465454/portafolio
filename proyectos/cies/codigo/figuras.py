"""CIES · contexto Perú vs Colombia con datos REALES del Banco Mundial (../datos/bm.csv).
Son series de contexto: no son los resultados del ensayo."""
import csv, os
import numpy as np
import matplotlib.pyplot as plt
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'comun'))
from estilo import *

aplicar()
D = {}
for r in csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "datos", "bm.csv"))):
    D.setdefault((r["indicador"], r["pais"]), {})[int(r["anio"])] = float(r["valor"])
NOTA = "Fuente: Banco Mundial, Indicadores del Desarrollo Mundial (API, descargado dic. 2026). Elaboración propia."
C = {"PER": COBRE, "COL": AZUL}
N = {"PER": "Perú", "COL": "Colombia"}


def serie(ax, ind, titulo, ylab, marcar=True):
    for p in ("COL", "PER"):
        s = D[(ind, p)]; x = sorted(s); y = [s[a] for a in x]
        ax.plot(x, y, color=C[p], lw=2.4, marker="o" if len(x) < 15 else None, ms=4.5)
        ax.annotate(f"{N[p]} {y[-1]:,.0f}".replace(",", " ") if y[-1] > 1000 else f"{N[p]} {y[-1]:.1f}", (x[-1], y[-1]), xytext=(7, 0) if x[-1] >= 2024 else (0, -15),
                    textcoords="offset points", color=C[p], fontweight="bold", va="center", fontsize=10, ha="left" if x[-1] >= 2024 else "center")
    ax.set_title(titulo); ax.set_ylabel(ylab); ax.set_xlim(1999, 2029.5)


# 1 · Desigualdad y PIB per cápita -----------------------------------------------------
fig, (a, b) = plt.subplots(1, 2, figsize=(11, 4.6))
serie(a, "SI.POV.GINI", "Desigualdad (índice de Gini)", "0 = igualdad · 100 = desigualdad total")
serie(b, "NY.GDP.PCAP.PP.KD", "PIB por persona", "USD constantes 2021 (PPA)")
b.yaxis.set_major_formatter(lambda v, _: f"{v:,.0f}".replace(",", " "))
fig.tight_layout(rect=(0, .05, 1, 1)); guardar(fig, "cies-1-desigualdad-pib", NOTA)

# 2 · Jóvenes: empleo y ni-ni ----------------------------------------------------------
fig, (a, b) = plt.subplots(1, 2, figsize=(11, 4.6))
serie(a, "SL.UEM.1524.ZS", "Desempleo juvenil (15–24 años)", "% de la fuerza laboral joven")
serie(b, "SL.UEM.NEET.ZS", "Jóvenes que ni estudian ni trabajan", "% de los jóvenes de 15–24")
fig.tight_layout(rect=(0, .05, 1, 1)); guardar(fig, "cies-2-jovenes", NOTA)

# 3 · Educación superior + comparación última cifra -----------------------------------
fig, (a, b) = plt.subplots(1, 2, figsize=(11, 4.6), gridspec_kw={"width_ratios": [1.15, 1]})
serie(a, "SE.TER.ENRR", "Acceso a educación superior", "matrícula bruta, % de la población en edad")
inds = [("SI.POV.GINI", "Gini"), ("SL.UEM.1524.ZS", "Desempleo\njuvenil %"), ("SL.UEM.NEET.ZS", "Ni estudian\nni trabajan %"), ("SE.TER.ENRR", "Educación\nsuperior %")]
y = np.arange(len(inds))[::-1]
for i, (k, t) in enumerate(inds):
    v = {p: D[(k, p)][max(D[(k, p)])] for p in C}
    for off, p in ((.17, "PER"), (-.17, "COL")):
        b.barh(y[i] + off, v[p], height=.3, color=C[p])
        b.text(v[p] + 1, y[i] + off, f"{v[p]:.0f}", va="center", fontsize=9.5, color=C[p], fontweight="bold")
b.set_yticks(y, [t for _, t in inds]); b.set_title("Última cifra disponible"); b.grid(axis="y", visible=False)
b.set_xlim(0, 95)
b.legend(handles=[plt.Rectangle((0, 0), 1, 1, color=C[p]) for p in ("PER", "COL")], labels=["Perú", "Colombia"], loc="upper right")
fig.tight_layout(rect=(0, .05, 1, 1)); guardar(fig, "cies-3-comparacion", NOTA)
