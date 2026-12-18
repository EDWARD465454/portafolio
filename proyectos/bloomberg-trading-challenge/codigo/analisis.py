"""Análisis de acciones, commodities y carteras con datos reales de mercado de 2024 (Yahoo Finance; ver bajar_datos.py).
Calcula retorno, volatilidad, Sharpe, caída máxima y beta; correlaciones; frontera eficiente (solo largos, tope 25 % por activo)
y una prueba fuera de muestra (se estima con enero–junio y se evalúa en julio–diciembre).
Es un análisis de portafolio hecho con datos públicos de mercado.
Uso: python3 proyectos/bloomberg-trading-challenge/codigo/analisis.py   (requiere numpy, pandas, scipy, matplotlib)"""
import os, sys
import numpy as np, pandas as pd
import matplotlib.pyplot as plt
from scipy.optimize import minimize
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', '..', 'comun')); sys.path.insert(0, AQUI)
from estilo import *
from bajar_datos import ACTIVOS

P = pd.read_csv(os.path.join(AQUI, '..', 'datos', 'precios_2024.csv'), index_col=0, parse_dates=True)
RF = P['^IRX'].mean() / 100                      # tasa libre de riesgo: promedio 2024 de la letra a 13 semanas
U = [k for k in ACTIVOS if k not in ('SPY', '^IRX')]   # universo de la cartera
NOM = {k: v[0] for k, v in ACTIVOS.items()}; CLASE = {k: v[1] for k, v in ACTIVOS.items()}
R = P[U + ['SPY']].pct_change().dropna()
A = 252

def mdd(r): c = (1 + r).cumprod(); return float((c / c.cummax() - 1).min())
def stats(r, rf=RF):
    ret = float((1 + r).prod() - 1); n = len(r)
    ar = (1 + ret) ** (A / n) - 1; vol = float(r.std() * np.sqrt(A))
    return dict(retorno=ret, ret_anualizado=ar, volatilidad=vol, sharpe=(ar - rf) / vol if vol else np.nan, caida_maxima=mdd(r))

tab = pd.DataFrame({k: stats(R[k]) for k in R.columns}).T
tab['beta_SPY'] = [R[k].cov(R['SPY']) / R['SPY'].var() for k in tab.index]
tab['corr_cobre'] = [R[k].corr(R['HG=F']) for k in tab.index]
tab.insert(0, 'clase', [CLASE[k] for k in tab.index]); tab.insert(0, 'activo', [NOM[k] for k in tab.index])
tab.round(4).to_csv(os.path.join(AQUI, '..', 'datos', 'resumen_activos_2024.csv'), index_label='simbolo')

# ---------- carteras
def ports(mu, S, rf, tope=.25):
    n = len(mu); b = [(0, tope)] * n; c = ({'type': 'eq', 'fun': lambda w: w.sum() - 1},)
    w0 = np.ones(n) / n
    f = lambda w: (w @ mu - rf) / np.sqrt(w @ S @ w)
    mv = minimize(lambda w: w @ S @ w, w0, bounds=b, constraints=c, method='SLSQP').x
    ms = minimize(lambda w: -f(w), w0, bounds=b, constraints=c, method='SLSQP').x
    return mv, ms
def frontera(mu, S, tope=.25, k=40):
    n = len(mu); b = [(0, tope)] * n; pts = []
    for t in np.linspace(mu.min() + .02, mu.max() * .9, k):
        c = ({'type': 'eq', 'fun': lambda w: w.sum() - 1}, {'type': 'eq', 'fun': lambda w, t=t: w @ mu - t})
        r = minimize(lambda w: w @ S @ w, np.ones(n) / n, bounds=b, constraints=c, method='SLSQP')
        if r.success: pts.append((np.sqrt(r.x @ S @ r.x), t))
    return np.array(pts)
mu = R[U].mean().values * A; S = R[U].cov().values * A
w_mv, w_ms = ports(mu, S, RF)
w_eq = np.ones(len(U)) / len(U)
rng = np.random.default_rng(2024)
W = rng.dirichlet(np.ones(len(U)), 6000); W = W[(W <= .25).all(1)]
nube = np.c_[np.sqrt(np.einsum('ij,jk,ik->i', W, S, W)), W @ mu]
fr = frontera(mu, S)
def pt(w): return np.sqrt(w @ S @ w), w @ mu

carteras = {'Pesos iguales': w_eq, 'Mínima varianza': w_mv, 'Máximo Sharpe': w_ms}
filas = []
for nom, w in carteras.items():
    r = R[U] @ w; d = stats(r); d.update(cartera=nom, tramo='2024 completo (dentro de muestra)'); filas.append(d)
d = stats(R['SPY']); d.update(cartera='S&P 500 (ETF)', tramo='2024 completo (dentro de muestra)'); filas.append(d)
# ---------- fuera de muestra
corte = len(R) // 2
Rin, Rout = R.iloc[:corte], R.iloc[corte:]
mi, Si = Rin[U].mean().values * A, Rin[U].cov().values * A
a_mv, a_ms = ports(mi, Si, RF)
oos = {'Pesos iguales': w_eq, 'Mínima varianza (est. ene–jun)': a_mv, 'Máximo Sharpe (est. ene–jun)': a_ms}
curv = {}
for nom, w in oos.items():
    r = Rout[U] @ w; d = stats(r); d.update(cartera=nom, tramo='jul–dic 2024 (fuera de muestra)'); filas.append(d); curv[nom] = r
d = stats(Rout['SPY']); d.update(cartera='S&P 500 (ETF)', tramo='jul–dic 2024 (fuera de muestra)'); filas.append(d); curv['S&P 500 (ETF)'] = Rout['SPY']
res = pd.DataFrame(filas)[['tramo', 'cartera', 'retorno', 'ret_anualizado', 'volatilidad', 'sharpe', 'caida_maxima']]
res.round(4).to_csv(os.path.join(AQUI, '..', 'datos', 'carteras_2024.csv'), index=False)
pesos = pd.DataFrame({'activo': [NOM[k] for k in U], 'simbolo': U, 'pesos_iguales': w_eq, 'min_varianza': w_mv, 'max_sharpe': w_ms,
                      'min_var_ene_jun': a_mv, 'max_sharpe_ene_jun': a_ms}).round(4)
pesos.to_csv(os.path.join(AQUI, '..', 'datos', 'pesos_carteras.csv'), index=False)
print(tab.round(3).to_string()); print(res.round(3).to_string()); print(pesos.to_string())

# ---------- figuras
aplicar(); COL = {'Acción': AZUL, 'Acción minera': VERDE, 'Renta variable global': ORO, 'Bonos': GRIS, 'Metales': COBRE, 'Energía': INK, 'Agricultura': '#d49a6a', 'Índice': ARENA}
NOTA = "Datos de mercado 2024 (Yahoo Finance, precios ajustados). Análisis de portafolio."
fig, ax = plt.subplots(figsize=(10, 5.6))
for k in tab.index:
    ax.scatter(tab.loc[k, 'volatilidad'] * 100, tab.loc[k, 'ret_anualizado'] * 100, s=90, color=COL[CLASE[k]], zorder=3)
    if k in ('NVDA', 'CC=F', 'KC=F', 'NG=F', 'JPM', 'GC=F', 'SPY', 'FCX', 'SCCO', 'TLT', 'EPU', 'SI=F'):
        nombre = {'TLT': 'Bonos largos', 'SPY': 'S&P 500', 'EPU': 'Perú (ETF)', 'GC=F': 'Oro', 'HG=F': 'Cobre'}.get(k, NOM[k].replace(' (futuro)', '').replace(' (ETF)', ''))
        dx, dy = {'GC=F': (-8, 8), 'SPY': (4, -18), 'HG=F': (6, -15), 'TLT': (8, -12), 'EPU': (7, 6)}.get(k, (7, 5))
        ax.annotate(nombre, (tab.loc[k, 'volatilidad'] * 100, tab.loc[k, 'ret_anualizado'] * 100), (dx, dy), textcoords='offset points', fontsize=9.5, ha='right' if k == 'GC=F' else 'left')
ax.axhline(RF * 100, color=ARENA, ls=(0, (4, 3))); ax.text(ax.get_xlim()[1], RF * 100 + 2, ' tasa libre de riesgo', ha='right', fontsize=9, color=GRIS)
ax.set_xlabel("volatilidad anual (%)"); ax.set_ylabel("retorno anualizado (%)"); ax.set_title("Riesgo y retorno de cada activo, 2024", pad=14)
from matplotlib.lines import Line2D
ax.legend(handles=[Line2D([], [], marker='o', ls='', color=c, label=l) for l, c in COL.items()], loc='center right', fontsize=9)
fig.tight_layout(rect=(0, .04, 1, 1)); guardar(fig, "bloomberg-4-riesgo-retorno", NOTA)

C = R[U].corr()
fig, ax = plt.subplots(figsize=(9.6, 8.2)); ax.grid(False)
im = ax.imshow(C.values, cmap=plt.matplotlib.colors.LinearSegmentedColormap.from_list('c', ['#f4f6fa', '#9aa6b8', '#101b30']), vmin=-.2, vmax=1)
nm = [NOM[k].replace(' (futuro)', '').replace('Petróleo WTI', 'Petróleo').replace('Freeport-McMoRan', 'Freeport').replace('Southern Copper', 'S. Copper') for k in U]
nm = [x.replace('Mercados emergentes (ETF)', 'Emergentes').replace('Bonos del Tesoro 20+ años (ETF)', 'Bonos largos').replace('Perú (ETF)', 'Perú') for x in nm]
ax.set_xticks(range(len(U)), nm, rotation=40, ha='right', fontsize=9.5); ax.set_yticks(range(len(U)), nm, fontsize=9.5)
for i in range(len(U)):
    for j in range(len(U)): ax.text(j, i, f"{C.values[i, j]:.2f}", ha='center', va='center', fontsize=8.5, color='white' if C.values[i, j] > .55 else INK)
for s_ in ax.spines.values(): s_.set_visible(False)
ax.set_title("Correlación de los retornos diarios, 2024", pad=14)
fig.tight_layout(rect=(0, .04, 1, 1)); guardar(fig, "bloomberg-5-correlaciones", NOTA)

fig, ax = plt.subplots(figsize=(10, 5.6))
ax.scatter(nube[:, 0] * 100, nube[:, 1] * 100, s=7, color=ARENA, alpha=.6, label="carteras al azar (tope 25 %)", zorder=2)
ax.plot(fr[:, 0] * 100, fr[:, 1] * 100, color=AZUL, lw=2.6, label="frontera eficiente", zorder=4)
for w, l, m, c in [(w_eq, 'pesos iguales', 's', GRIS), (w_mv, 'mínima varianza', 'D', AZUL), (w_ms, 'máximo Sharpe', '*', COBRE)]:
    x, y = pt(w); ax.scatter(x * 100, y * 100, s=170 if m == '*' else 90, marker=m, color=c, zorder=5, label=l)
x, y = R['SPY'].std() * np.sqrt(A), stats(R['SPY'])['ret_anualizado']; ax.scatter(x * 100, y * 100, s=90, marker='o', color='white', edgecolor=INK, zorder=5, label="S&P 500")
ax.set_xlabel("volatilidad anual (%)"); ax.set_ylabel("retorno anualizado (%)"); ax.set_title("Frontera eficiente con 20 activos, 2024 (dentro de muestra)", pad=14)
ax.legend(loc='lower right', fontsize=9.5); fig.tight_layout(rect=(0, .04, 1, 1)); guardar(fig, "bloomberg-6-frontera", NOTA + " Pesos estimados con los mismos datos.")

fig, (a1, a2) = plt.subplots(2, 1, figsize=(10, 6.6), sharex=True, gridspec_kw={'height_ratios': [2, 1]})
sty = {'Pesos iguales': (GRIS, 1.8), 'Mínima varianza (est. ene–jun)': (AZUL, 2.2), 'Máximo Sharpe (est. ene–jun)': (COBRE, 2.2), 'S&P 500 (ETF)': (ARENA, 2.2)}
for nom, r in curv.items():
    c = (1 + r).cumprod() * 100; col, lw = sty[nom]
    a1.plot(c.index, c.values, color=col, lw=lw, label=nom, zorder=3)
    dd = (c / c.cummax() - 1) * 100; a2.plot(dd.index, dd.values, color=col, lw=lw * .8)
a1.axhline(100, color=ARENA, ls=(0, (4, 3)), lw=1); a1.set_ylabel("valor (inicio = 100)"); a1.legend(loc='upper left', fontsize=9)
a1.set_title("Prueba fuera de muestra: pesos estimados con enero–junio, evaluados de julio a diciembre", pad=14)
a2.set_ylabel("caída desde el máximo (%)"); fig.tight_layout(rect=(0, .04, 1, 1)); guardar(fig, "bloomberg-7-fuera-de-muestra", NOTA)

# ---------- documento
def pc(x): return f"{x*100:.1f} %"
t = tab.copy()
md = f"""# Análisis de mercado 2024: activos, commodities y carteras

Análisis con **datos reales de mercado de 2024** (Yahoo Finance, precios ajustados; {len(P)} días de negociación). Se reproduce con `python3 proyectos/bloomberg-trading-challenge/codigo/bajar_datos.py` y `analisis.py`. 

## Método

- Retornos diarios simples; anualización con 252 días. Tasa libre de riesgo: promedio de 2024 de la letra del Tesoro a 13 semanas (^IRX), {RF*100:.2f} %.
- Sharpe = (retorno anualizado − tasa libre) / volatilidad anual. Caída máxima = peor descenso desde un máximo previo.
- Carteras de solo posiciones largas, con tope de 25 % por activo, sobre 20 activos: 7 acciones (Apple, Microsoft, Nvidia, JPMorgan, Exxon, Freeport, Southern Copper), ETF de Perú y de mercados emergentes, bonos del Tesoro de largo plazo, metales (cobre, oro, plata), energía (petróleo, gas natural) y agricultura (maíz, soya, trigo, café, cacao) WTI.
- Frontera eficiente y carteras de mínima varianza y máximo Sharpe con optimización (SLSQP).
- **Prueba fuera de muestra:** los pesos se estiman con enero–junio y se evalúan en julio–diciembre.

## Activos

| Activo | Clase | Retorno 2024 | Volatilidad anual | Sharpe | Caída máxima | Beta vs S&P 500 | Correlación con cobre |
|---|---|---|---|---|---|---|---|
""" + '\n'.join(f"| {t.loc[k,'activo']} | {t.loc[k,'clase']} | {pc(t.loc[k,'retorno'])} | {pc(t.loc[k,'volatilidad'])} | {t.loc[k,'sharpe']:.2f} | {pc(t.loc[k,'caida_maxima'])} | {t.loc[k,'beta_SPY']:.2f} | {t.loc[k,'corr_cobre']:.2f} |" for k in t.index) + """

## Carteras

| Tramo | Cartera | Retorno | Volatilidad anual | Sharpe | Caída máxima |
|---|---|---|---|---|---|
""" + '\n'.join(f"| {r.tramo} | {r.cartera} | {pc(r.retorno)} | {pc(r.volatilidad)} | {r.sharpe:.2f} | {pc(r.caida_maxima)} |" for r in res.itertuples()) + """

Pesos de cada cartera en [`../datos/pesos_carteras.csv`](../datos/pesos_carteras.csv).

## Cómo leerlo y sus límites

- Las carteras «máximo Sharpe» y «mínima varianza» de la frontera usan los mismos datos con los que se evalúan: son resultados dentro de muestra y favorables por construcción. La prueba de julio a diciembre es la que dice cuánto se sostiene la idea.
- Un año es una muestra corta; 2024 estuvo dominado por pocas acciones (en especial Nvidia). Los pesos óptimos son muy sensibles a los retornos esperados.
- Los futuros se usan con el precio continuo que publica Yahoo; no incluyen costos de roll, comisiones ni deslizamiento.
"""
open(os.path.join(AQUI, '..', 'docs', 'analisis-mercado-2024.md'), 'w', encoding='utf8').write(md)
