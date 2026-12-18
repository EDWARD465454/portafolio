"""Las Bambas · figuras con cifras publicadas por MMG (datos/*.csv, con la fuente de cada cifra)."""
import csv, os, sys
import numpy as np
import matplotlib.pyplot as plt
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "comun"))
from estilo import *

aplicar()
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "datos")
leer = lambda n: list(csv.DictReader(open(os.path.join(D, n), encoding="utf-8")))
num = lambda x: None if x == "" else float(x)
NOTA = "Fuente: informes de MMG Limited (ver datos/*.csv, columna «fuente»). Cobre contenido en concentrado."

# 1 · Producción anual de cobre y molibdeno ---------------------------------------------------
an = leer("produccion_anual.csv")
anios = [int(r["anio"]) for r in an]; cu = np.array([float(r["cobre_t"]) / 1000 for r in an])
fig, (a, b) = plt.subplots(1, 2, figsize=(11.5, 4.8), gridspec_kw={"width_ratios": [1.7, 1]})
cols = [COBRE if y == 2025 else AZUL for y in anios]
a.bar(anios, cu, color=cols, width=.7, zorder=3)
a.bar([2026], [400], facecolor="none", edgecolor=COBRE, hatch="///", linestyle="--", width=.7, zorder=3)
for y, v in zip(anios, cu): a.text(y, v + 6, f"{v:.0f}", ha="center", fontsize=9)
a.text(2026, 406, "≈400\n(guía)", ha="center", fontsize=8.5, color=COBRE)
a.set(title="Cobre: producción anual (miles de t)", xticks=anios + [2026], ylim=(0, 520)); a.tick_params(axis="x", labelsize=9)
mo = [(int(r["anio"]), float(r["molibdeno_t"])) for r in an if r["molibdeno_t"]]
b.bar([str(y) for y, _ in mo], [v for _, v in mo], color=ORO, width=.65, zorder=3)
for i, (_, v) in enumerate(mo): b.text(i, v + 80, f"{v:,.0f}", ha="center", fontsize=9)
b.set(title="Molibdeno (t)", ylim=(0, 5600)); b.tick_params(axis="x", labelsize=9)
fig.tight_layout(rect=(0, .05, 1, 1)); guardar(fig, "lasbambas-1-produccion", NOTA + " 2026: guía de MMG.")

# 2 · Trimestres ------------------------------------------------------------------------------------
tr = leer("produccion_trimestral.csv")
años = sorted({int(r["anio"]) for r in tr})
fig, axs = plt.subplots(1, len(años), figsize=(12, 4.3), sharey=True)
for ax, y in zip(axs, años):
    d = {int(r["trimestre"]): float(r["cobre_t"]) / 1000 for r in tr if int(r["anio"]) == y}
    qs = [1, 2, 3, 4]
    ax.bar([f"T{q}" for q in qs if q in d], [d[q] for q in qs if q in d], color=AZUL, width=.65, zorder=3)
    for i, q in enumerate([q for q in qs if q in d]): ax.text(i, d[q] + 2, f"{d[q]:.0f}", ha="center", fontsize=9)
    ax.set_title(str(y), fontsize=11.5); ax.set_ylim(0, 125); ax.grid(axis="x", visible=False)
axs[0].set_ylabel("miles de t de cobre")
fig.suptitle("Producción trimestral de cobre (años con datos publicados)", x=.012, ha="left", fontweight="bold", fontsize=12.5)
fig.tight_layout(rect=(0, .05, 1, .95))
guardar(fig, "lasbambas-2-trimestres", NOTA + " 2025: T1 y T2 no figuran por separado en los informes revisados.")

# 3 · Finanzas ----------------------------------------------------------------------------------------
fin = leer("financiero.csv"); con = [r for r in fin if r["ingresos_musd"]]
fig, (a, b) = plt.subplots(1, 2, figsize=(11.5, 4.6), gridspec_kw={"width_ratios": [1.2, 1]})
x = np.arange(len(con)); w = .36
rev = [float(r["ingresos_musd"]) for r in con]; ebt = [float(r["ebitda_musd"]) for r in con]
a.bar(x - w / 2, rev, w, color=AZUL, label="Ingresos", zorder=3); a.bar(x + w / 2, ebt, w, color=COBRE, label="EBITDA", zorder=3)
for i in range(len(con)):
    a.text(i - w / 2, rev[i] + 60, f"{rev[i]:,.0f}", ha="center", fontsize=9); a.text(i + w / 2, ebt[i] + 60, f"{ebt[i]:,.0f}", ha="center", fontsize=9)
    a.text(i, -520, f"margen {ebt[i] / rev[i] * 100:.0f} %", ha="center", fontsize=9, color=GRIS)
a.set(title="Ingresos y EBITDA (millones de US$)", xticks=x, xticklabels=[r["anio"] for r in con], ylim=(-700, 5200)); a.legend(loc="upper left")
c1 = [(r["anio"], float(r["costo_c1_usd_lb"])) for r in fin if r["costo_c1_usd_lb"]]
b.plot([k for k, _ in c1], [v for _, v in c1], color=COBRE, lw=2.4, marker="o")
for k, v in c1: b.text(k, v + .07, f"{v:.2f}", ha="center", fontsize=9)
b.scatter(["2026*"], [0.68], facecolor="white", edgecolor=COBRE, s=60, zorder=4); b.text("2026*", .68 + .07, "0.68", ha="center", fontsize=9)
b.set(title="Costo C1 (US$ por libra)", ylim=(0, 1.9)); b.text(0, .03, "* enero–septiembre 2026, no auditado", fontsize=8.5, color=GRIS, transform=b.transAxes)
fig.tight_layout(rect=(0, .05, 1, 1)); guardar(fig, "lasbambas-3-finanzas", "Fuente: informes de MMG Limited (datos/financiero.csv, datos/operacion_2025.csv).")
