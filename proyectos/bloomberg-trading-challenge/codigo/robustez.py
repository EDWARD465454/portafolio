"""Trading 2024 · pruebas de robustez: backtest mensual con ventana móvil, tope por activo y bootstrap de bloques.
Uso: python3 proyectos/bloomberg-trading-challenge/codigo/robustez.py  (después de analisis.py)"""
import os, sys
import numpy as np, pandas as pd
import matplotlib.pyplot as plt
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', '..', 'comun'))
from estilo import *
aplicar()
from analisis import R, U, RF, A, ports, stats
NOTA = "Datos de mercado 2024 (Yahoo Finance, precios ajustados). Pesos de cada mes estimados solo con los 3 meses anteriores; sin costos de transacción."

# ---------- 1. backtest mensual (ventana móvil de 3 meses, tope 25 %)
meses = sorted(set(R.index.to_period('M')))
res = {k: [] for k in ('Pesos iguales', 'Mínima varianza', 'Máximo Sharpe', 'S&P 500 (ETF)')}
idx = []
for m in meses[3:]:
    ini = R[(R.index.to_period('M') >= m - 3) & (R.index.to_period('M') < m)]
    mu = ini[U].mean().values * A; S = ini[U].cov().values * A
    mv, ms = ports(mu, S, RF)
    ev = R[R.index.to_period('M') == m]
    res['Pesos iguales'].append(ev[U].mean(axis=1)); res['Mínima varianza'].append(ev[U] @ mv)
    res['Máximo Sharpe'].append(ev[U] @ ms); res['S&P 500 (ETF)'].append(ev['SPY'])
B = pd.DataFrame({k: pd.concat(v) for k, v in res.items()})
tabla = pd.DataFrame({k: stats(B[k]) for k in B.columns}).T

# ---------- 2. bootstrap de bloques (5 días) del Sharpe y de la diferencia con el S&P 500
rng = np.random.default_rng(7); n = len(B); L = 5; NB = 4000
def sh(x): 
    a = x.mean() * A; v = x.std() * np.sqrt(A); return (a - RF) / v
Bv = B.values; cols = list(B.columns); out = np.zeros((NB, len(cols)))
for b in range(NB):
    st = rng.integers(0, n, size=int(np.ceil(n / L)))
    ix = (st[:, None] + np.arange(L)[None, :]).ravel()[:n] % n
    out[b] = [sh(Bv[ix, j]) for j in range(len(cols))]
ci = pd.DataFrame({c: [np.percentile(out[:, j], 2.5), np.percentile(out[:, j], 97.5)] for j, c in enumerate(cols)}, index=['lo', 'hi']).T
tabla['sharpe_ic_inf'] = ci['lo']; tabla['sharpe_ic_sup'] = ci['hi']
j0 = cols.index('S&P 500 (ETF)')
tabla['dif_sharpe_vs_SPY'] = [sh(Bv[:, j]) - sh(Bv[:, j0]) for j in range(len(cols))]
tabla['prob_mejor_que_SPY'] = [float(np.mean(out[:, j] - out[:, j0] > 0)) for j in range(len(cols))]
tabla.round(4).to_csv(os.path.join(AQUI, '..', 'datos', 'backtest_mensual_bootstrap.csv'), index_label='cartera')

# ---------- 3. sensibilidad al tope por activo (pesos con ene–jun, evaluación jul–dic)
from analisis import corte
tr = R.iloc[:corte]; te = R.iloc[corte:]
sens = []
for tope in (.15, .25, .35, .5, 1.0):
    mv, ms = ports(tr[U].mean().values * A, tr[U].cov().values * A, RF, tope)
    for nom, w in (('Mínima varianza', mv), ('Máximo Sharpe', ms)):
        s = stats(te[U] @ w); sens.append(dict(tope=tope, cartera=nom, retorno=s['retorno'], sharpe=s['sharpe'], caida_maxima=s['caida_maxima']))
sens = pd.DataFrame(sens); sens.round(4).to_csv(os.path.join(AQUI, '..', 'datos', 'sensibilidad_tope.csv'), index=False)
s_spy = stats(te['SPY'])

# ---------- figura
fig, (a, b) = plt.subplots(1, 2, figsize=(12, 5.2), gridspec_kw=dict(width_ratios=[1.35, 1]))
cc = {'Pesos iguales': GRIS, 'Mínima varianza': AZUL, 'Máximo Sharpe': COBRE, 'S&P 500 (ETF)': ARENA}
for k in B.columns: a.plot((1 + B[k]).cumprod() * 100, color=cc[k], lw=2.4 if k != 'Pesos iguales' else 1.8, label=k)
a.axhline(100, color=ARENA, ls=(0, (4, 3)), lw=1); a.set_ylabel('valor (inicio = 100)'); a.set_title('Backtest mensual, abril–diciembre 2024', pad=12)
a.legend(loc='upper left', fontsize=9.5)
import matplotlib.dates as md_; a.xaxis.set_major_formatter(md_.DateFormatter('%b'))
y = np.arange(len(cols))[::-1]
for yi, k in zip(y, cols):
    b.plot([ci.loc[k, 'lo'], ci.loc[k, 'hi']], [yi, yi], color=cc[k], lw=4, solid_capstyle='round')
    b.scatter(tabla.loc[k, 'sharpe'], yi, color=INK, zorder=3, s=36)
b.set_yticks(y); b.set_yticklabels(cols, fontsize=10); b.axvline(0, color=ARENA, lw=1)
b.set_xlabel('Sharpe e intervalo de confianza 95 %'); b.set_title('Cuánta incertidumbre hay', pad=12)
fig.tight_layout(rect=(0, .05, 1, 1)); guardar(fig, 'bloomberg-8-backtest-bootstrap', NOTA + " Intervalos: bootstrap de bloques de 5 días, 4,000 réplicas.")

pc = lambda x: f"{x*100:.1f}"
md = ["# Robustez del análisis de mercado 2024\n",
 "Backtest mensual con ventana móvil de 3 meses (abril–diciembre, tope 25 % por activo), intervalos de confianza por bootstrap de bloques (5 días, 4,000 réplicas) y sensibilidad al tope por activo.\n",
 "## Backtest mensual (abril–diciembre 2024)\n", "| Cartera | Retorno % | Volatilidad % | Sharpe | IC 95 % del Sharpe | Caída máx. % | Prob. de superar al S&P 500 |", "|---|---|---|---|---|---|---|"]
for k in cols:
    t = tabla.loc[k]; md.append(f"| {k} | {pc(t.retorno)} | {pc(t.volatilidad)} | {t.sharpe:.2f} | [{t.sharpe_ic_inf:.2f}; {t.sharpe_ic_sup:.2f}] | {pc(t.caida_maxima)} | {'—' if k=='S&P 500 (ETF)' else pc(t.prob_mejor_que_SPY)+' %'} |")
md += ["", "## Sensibilidad al tope por activo (pesos ene–jun, evaluación jul–dic)\n", f"S&P 500 en el mismo tramo: retorno {pc(s_spy['retorno'])} %, Sharpe {s_spy['sharpe']:.2f}.\n", "| Tope | Cartera | Retorno % | Sharpe | Caída máx. % |", "|---|---|---|---|---|"]
for r in sens.itertuples(): md.append(f"| {int(r.tope*100)} % | {r.cartera} | {pc(r.retorno)} | {r.sharpe:.2f} | {pc(r.caida_maxima)} |")
open(os.path.join(AQUI, '..', 'docs', 'robustez-2024.md'), 'w', encoding='utf8').write('\n'.join(md) + '\n')
print('\n'.join(md))
