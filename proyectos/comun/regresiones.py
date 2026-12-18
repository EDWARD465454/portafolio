"""Regresiones simples con intervalos de confianza (MCO, 95 %) sobre datos reales del Banco Mundial.
1) Grau: tendencia anual del gasto de bolsillo en salud, 2000-2023 (puntos porcentuales por año).
2) PRONABEC: elasticidad de la matrícula superior respecto del PIB por habitante (log-log).
Salida: proyectos/puente-salud-grau/datos/regresion_tendencia.csv y proyectos/mentoria-pronabec/datos/regresion_elasticidad.csv"""
import os, numpy as np, pandas as pd
from scipy import stats
AQUI = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(AQUI, '..')

def mco(x, y):
    x = np.asarray(x, float); y = np.asarray(y, float); n = len(x)
    b, a, r, p, se = stats.linregress(x, y)
    t = stats.t.ppf(.975, n - 2)
    return dict(n=n, pendiente=b, ic_bajo=b - t * se, ic_alto=b + t * se, r2=r ** 2)

g = pd.read_csv(os.path.join(P, 'puente-salud-grau', 'datos', 'contexto_salud_bm.csv'))
filas = []
for pais, nom in (('PER', 'Perú'), ('COL', 'Colombia'), ('LCN', 'América Latina y el Caribe')):
    s = g[(g.indicador == 'SH.XPD.OOPC.CH.ZS') & (g.pais == pais) & (g.anio <= 2023)]
    filas.append(dict(pais=nom, **mco(s.anio, s.valor)))
pd.DataFrame(filas).round(3).to_csv(os.path.join(P, 'puente-salud-grau', 'datos', 'regresion_tendencia.csv'), index=False)
print(pd.DataFrame(filas).round(3).to_string())

b = pd.read_csv(os.path.join(P, 'cies', 'datos', 'bm.csv'))
filas = []
for pais, nom in (('PER', 'Perú'), ('COL', 'Colombia')):
    e = b[(b.pais == pais) & (b.indicador == 'SE.TER.ENRR')][['anio', 'valor']].rename(columns={'valor': 'mat'})
    q = b[(b.pais == pais) & (b.indicador == 'NY.GDP.PCAP.PP.KD')][['anio', 'valor']].rename(columns={'valor': 'pib'})
    m = e.merge(q, on='anio')
    filas.append(dict(pais=nom, **mco(np.log(m.pib), np.log(m.mat))))
pd.DataFrame(filas).round(3).to_csv(os.path.join(P, 'mentoria-pronabec', 'datos', 'regresion_elasticidad.csv'), index=False)
print(pd.DataFrame(filas).round(3).to_string())
