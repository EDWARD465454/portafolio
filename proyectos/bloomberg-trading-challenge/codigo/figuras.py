"""Bloomberg Global Trading Challenge · figuras de SIMULACIÓN (datos sintéticos, semilla fija).
Ilustran las ideas que se usan para pensar el riesgo; no son resultados del equipo."""
import numpy as np
import matplotlib.pyplot as plt
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'comun'))
from estilo import *

aplicar()
rng = np.random.default_rng(2024)
NOTA = "Simulación con datos sintéticos (semilla 2024). Ilustra el método; no son resultados de la competencia."

# 1 · Abanico de trayectorias de un activo (movimiento browniano geométrico) --------------------
mu, sig, T, n = .09, .22, 1.0, 252
t = np.linspace(0, T, n + 1)
z = rng.standard_normal((4000, n))
P = 100 * np.exp(np.cumsum((mu - .5 * sig**2) / n + sig * np.sqrt(1 / n) * z, axis=1))
P = np.hstack([np.full((4000, 1), 100.), P])
fig, ax = plt.subplots(figsize=(11, 4.8))
for i in range(40): ax.plot(t, P[i], color=AZUL, lw=.5, alpha=.35)
q = np.percentile(P, [5, 25, 50, 75, 95], axis=0)
ax.fill_between(t, q[0], q[4], color=AZUL, alpha=.12, label="90 % de los casos"); ax.fill_between(t, q[1], q[3], color=AZUL, alpha=.2, label="50 % de los casos")
ax.plot(t, q[2], color=COBRE, lw=2.6, label="Mediana"); ax.axhline(100, color=GRIS, lw=1, ls=(0, (4, 3)))
ax.set_title("Un precio, miles de futuros posibles (1 año, base 100)"); ax.set_xlabel("Fracción del año"); ax.set_ylabel("Precio simulado")
ax.legend(loc="upper left"); fig.tight_layout(rect=(0, .05, 1, 1)); guardar(fig, "bloomberg-1-abanico", NOTA)

# 2 · Distribución del valor final ----------------------------------------------------------------
fin = P[:, -1]
fig, ax = plt.subplots(figsize=(11, 4.2))
ax.hist(fin, bins=60, color=AZUL, alpha=.8, edgecolor="white")
p5, p50 = np.percentile(fin, [5, 50]); pp = (fin < 100).mean() * 100
ax.axvline(100, color=GRIS, ls=(0, (4, 3))); ax.axvline(p5, color=COBRE, lw=2); ax.axvline(p50, color=VERDE, lw=2)
top = ax.get_ylim()[1]
ax.text(150, top * .88, f"Línea gris: precio inicial (100).\n{pp:.0f} % de las trayectorias perdió dinero.", color=GRIS, va="top")
ax.text(150, top * .66, f"Línea verde: mediana = {p50:.0f}", color=VERDE, fontweight="bold", va="top")
ax.text(150, top * .52, f"Línea cobre: en 5 % de los casos\nel valor final es menor a {p5:.0f}", color=COBRE, fontweight="bold", va="top")
ax.set_title("¿Dónde termina el precio después de un año?"); ax.set_xlabel("Valor final (inicio = 100)"); ax.set_ylabel("Número de escenarios")
fig.tight_layout(rect=(0, .05, 1, 1)); guardar(fig, "bloomberg-2-distribucion", NOTA)

# 3 · Riesgo y retorno de carteras aleatorias --------------------------------------------------
mus = np.array([.06, .09, .11, .14, .05]); sg = np.array([.12, .20, .26, .34, .08])
nom = ["Bonos", "Índice", "Sector A", "Sector B", "Caja"]
R = np.array([[1, .3, .25, .2, 0], [.3, 1, .7, .6, 0], [.25, .7, 1, .55, 0], [.2, .6, .55, 1, 0], [0, 0, 0, 0, 1]])
S = np.outer(sg, sg) * R
w = rng.dirichlet(np.ones(5), 3000)
ret = w @ mus; rie = np.sqrt(np.einsum("ij,jk,ik->i", w, S, w))
fig, ax = plt.subplots(figsize=(11, 4.8))
sc = ax.scatter(rie * 100, ret * 100, c=ret / rie, cmap="viridis", s=9, alpha=.75)
ax.scatter(sg * 100, mus * 100, color=COBRE, s=70, zorder=3)
for i, nme in enumerate(nom): ax.annotate(nme, (sg[i] * 100, mus[i] * 100), xytext=(7, -3), textcoords="offset points", color=COBRE, fontweight="bold")
cb = fig.colorbar(sc, ax=ax, pad=.01); cb.set_label("retorno por unidad de riesgo")
ax.set_xlim(5, 40); ax.set_xlabel("Riesgo (volatilidad anual, %)"); ax.set_ylabel("Retorno esperado anual (%)")
ax.set_title("3 000 carteras al azar: mezclar activos reduce el riesgo")
fig.tight_layout(rect=(0, .05, 1, 1)); guardar(fig, "bloomberg-3-carteras", NOTA + " Activos y parámetros supuestos.")
