"""CIES · tendencia del ingreso por persona de Perú y Colombia por tramos (regresión log-lineal con intervalo de confianza 95 %)
y robustez al corte del tramo. Datos: Banco Mundial (datos/bm.csv). Salida: datos/tendencias.csv, docs/robustez.md y figura."""
import os, sys
import numpy as np, pandas as pd
from scipy import stats as st
import matplotlib.pyplot as plt
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', '..', 'comun'))
from estilo import *
aplicar()
d = pd.read_csv(os.path.join(AQUI, '..', 'datos', 'bm.csv'))
g = {p: d[(d.indicador == 'NY.GDP.PCAP.PP.KD') & (d.pais == p)].set_index('anio').valor.dropna() for p in ('PER', 'COL')}
NOM = {'PER': 'Perú', 'COL': 'Colombia'}
TR = [(2000, 2013), (2014, 2019), (2020, 2025)]
def tend(s, a, b):
    x = s.loc[a:b]; r = st.linregress(x.index.values.astype(float), np.log(x.values))
    t = st.t.ppf(.975, len(x) - 2); c = np.exp(r.slope) - 1
    return c, np.exp(r.slope - t * r.stderr) - 1, np.exp(r.slope + t * r.stderr) - 1
filas = []
for p in g:
    for a, b in TR:
        c, lo, hi = tend(g[p], a, min(b, int(g[p].index.max()))); filas.append(dict(pais=NOM[p], tramo=f'{a}–{b}', crecimiento_anual=round(c, 4), ic95_inf=round(lo, 4), ic95_sup=round(hi, 4)))
T = pd.DataFrame(filas); T.to_csv(os.path.join(AQUI, '..', 'datos', 'tendencias.csv'), index=False)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 5), gridspec_kw=dict(width_ratios=[1.2, 1]))
for p, col in (('PER', COBRE), ('COL', AZUL)):
    s = g[p] / g[p].loc[2000] * 100; a1.plot(s.index, s.values, color=col, lw=2.6, label=NOM[p])
a1.axvspan(2020 - .5, 2020 + .5, color=ARENA, alpha=.35, lw=0); a1.set_ylabel('ingreso por persona, PPA (2000 = 100)'); a1.set_title('Ingreso por persona desde 2000', pad=12); a1.legend(loc='upper left')
y0 = 0
for p, col in (('Perú', COBRE), ('Colombia', AZUL)):
    for r in T[T.pais == p].itertuples():
        a2.plot([r.ic95_inf * 100, r.ic95_sup * 100], [y0, y0], color=col, lw=5, solid_capstyle='round'); a2.scatter(r.crecimiento_anual * 100, y0, color=INK, s=36, zorder=3)
        a2.text(r.ic95_sup * 100 + .15, y0, f'{r.crecimiento_anual*100:.1f} %', va='center', fontsize=10); y0 += 1
    y0 += .6
a2.set_yticks([0, 1, 2, 3.6, 4.6, 5.6]); a2.set_yticklabels([f'Perú {t}' for t, in [(f'{a}–{b}',) for a, b in TR]] + [f'Colombia {a}–{b}' for a, b in TR], fontsize=10)
a2.invert_yaxis(); a2.axvline(0, color=ARENA, lw=1); a2.set_xlabel('crecimiento anual (%) e intervalo de confianza 95 %'); a2.set_title('Ritmo de crecimiento por tramo', pad=12)
fig.tight_layout(rect=(0, .05, 1, 1)); guardar(fig, 'cies-7-tendencias', 'Fuente: Banco Mundial (PIB per cápita, PPA, dólares constantes), descarga de dic. 2026. Regresión log-lineal por tramo; el tramo 2020–2025 tiene pocos puntos.')
md = ['# Tendencia del ingreso por persona por tramos\n', 'Regresión de log(ingreso por persona, PPA) sobre el año en cada tramo; crecimiento anual = exp(pendiente) − 1, con intervalo de confianza 95 %. Fuente: Banco Mundial.\n', '| País | Tramo | Crecimiento anual | IC 95 % |', '|---|---|---|---|']
for r in T.itertuples(): md.append(f'| {r.pais} | {r.tramo} | {r.crecimiento_anual*100:.1f} % | [{r.ic95_inf*100:.1f}; {r.ic95_sup*100:.1f}] |')
open(os.path.join(AQUI, '..', 'docs', 'robustez.md'), 'w', encoding='utf8').write('\n'.join(md) + '\n'); print('\n'.join(md))
