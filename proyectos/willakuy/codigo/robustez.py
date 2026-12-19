"""Willakuy · robustez de la línea de base «solo calendario»: AUC con intervalo de confianza (bootstrap por años),
por distrito (Curahuasi y Huanipaca) y por tamaño de ventana de suavizado. Salida: datos/robustez_linea_base.csv, docs/robustez.md y figura."""
import os, sys
import numpy as np, pandas as pd
import matplotlib.pyplot as plt
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', '..', 'comun'))
from estilo import *
aplicar()
d = pd.read_csv(os.path.join(AQUI, '..', 'datos', 'focos_viirs_apurimac_2013-2025.csv'), encoding='utf-8-sig')
d['f'] = pd.to_datetime(d['fecha_peru']); d['anio'] = d.f.dt.year
def auc(y, s):
    y = np.asarray(y); s = np.asarray(s); pos, neg = s[y == 1], s[y == 0]
    return float((pos[:, None] > neg[None, :]).mean() + .5 * (pos[:, None] == neg[None, :]).mean())
def semanas(dist):
    c = d[d.distrito == dist].copy(); c['w'] = ((c.f.dt.dayofyear - 1) // 7).clip(upper=51)
    malla = pd.MultiIndex.from_product([range(2013, 2026), range(52)], names=['y', 'w'])
    W = c.groupby(['anio', 'w']).size().rename('n').rename_axis(['y', 'w']).reindex(malla, fill_value=0).reset_index()
    W['foco'] = (W.n >= 1).astype(int); return W
def predecir(W, k):
    p_ = np.zeros(len(W))
    for y in W.y.unique():
        p = W[W.y != y].groupby('w').foco.mean().reindex(range(52)).fillna(0)
        sm = p.rolling(k, center=True, min_periods=1).mean() if k > 1 else p
        p_[(W.y == y).values] = sm.reindex(W[W.y == y].w).values
    return p_
rng = np.random.default_rng(13); filas = []
for dist in ('Curahuasi', 'Huanipaca'):
    W = semanas(dist)
    for k in (1, 3, 5):
        W['p'] = predecir(W, k); a = auc(W.foco, W.p)
        yrs = list(W.y.unique()); bs = []
        for _ in range(500):
            ys = rng.choice(yrs, len(yrs)); g = pd.concat([W[W.y == y] for y in ys])
            if g.foco.nunique() == 2: bs.append(auc(g.foco, g.p))
        base = W.foco.mean(); brier = ((W.p - W.foco) ** 2).mean(); brier0 = ((base - W.foco) ** 2).mean()
        filas.append(dict(distrito=dist, suavizado_semanas=k, semanas_con_foco=round(float(base), 3), auc=round(a, 3),
                          ic95_inf=round(float(np.percentile(bs, 2.5)), 3), ic95_sup=round(float(np.percentile(bs, 97.5)), 3),
                          mejora_brier_pct=round(float(1 - brier / brier0) * 100, 1)))
T = pd.DataFrame(filas); T.to_csv(os.path.join(AQUI, '..', 'datos', 'robustez_linea_base.csv'), index=False)
fig, ax = plt.subplots(figsize=(9, 4.6))
x = 0
for dist, col in (('Curahuasi', COBRE), ('Huanipaca', AZUL)):
    for r in T[T.distrito == dist].itertuples():
        ax.plot([r.ic95_inf, r.ic95_sup], [x, x], color=col, lw=5, solid_capstyle='round'); ax.scatter(r.auc, x, color=INK, s=38, zorder=3)
        ax.text(r.ic95_sup + .008, x, f"{r.auc:.2f}", va='center', fontsize=10)
        x += 1
    x += .6
ax.set_yticks([0, 1, 2, 3.6, 4.6, 5.6]); ax.set_yticklabels([f"Curahuasi · suavizado {k}" for k in (1, 3, 5)] + [f"Huanipaca · suavizado {k}" for k in (1, 3, 5)], fontsize=10)
ax.invert_yaxis(); ax.axvline(.5, color=ARENA, ls=(0, (4, 3))); ax.text(.505, 2.8, 'azar (0.5)', fontsize=9, color=GRIS)
ax.set_xlim(.45, 1); ax.set_xlabel('AUC e intervalo de confianza 95 % (bootstrap por años)')
ax.set_title('La línea de base se repite en dos distritos y es estable', pad=14)
fig.tight_layout(rect=(0, .05, 1, 1)); guardar(fig, 'willakuy-10-robustez', 'Fuente: NASA VIIRS 375 m (Global Forest Watch), 2013–2025. Predicción de cada año con los otros 12; 500 réplicas.')
md = ['# Robustez de la línea de base «solo calendario»\n', 'Para cada año se predice qué semanas tendrán al menos una detección con lo ocurrido en los otros 12 años. Intervalo: bootstrap por años (500 réplicas). Mejora de Brier: reducción del error frente a la frecuencia media.\n',
      '| Distrito | Suavizado (semanas) | Semanas con foco | AUC | IC 95 % | Mejora Brier |', '|---|---|---|---|---|---|']
for r in T.itertuples(): md.append(f"| {r.distrito} | {r.suavizado_semanas} | {r.semanas_con_foco*100:.0f} % | {r.auc:.2f} | [{r.ic95_inf:.2f}; {r.ic95_sup:.2f}] | {r.mejora_brier_pct:.0f} % |")
open(os.path.join(AQUI, '..', 'docs', 'robustez.md'), 'w', encoding='utf8').write('\n'.join(md) + '\n'); print('\n'.join(md))
