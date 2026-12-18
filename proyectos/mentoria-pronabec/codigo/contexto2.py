"""PRONABEC · contexto 2: matrícula superior frente al ingreso por habitante, y desempleo juvenil (Banco Mundial; datos de cies/datos/bm.csv)."""
import os, sys
import pandas as pd
import matplotlib.pyplot as plt
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', '..', 'comun'))
from estilo import *
aplicar()
b = pd.read_csv(os.path.join(AQUI, '..', '..', 'cies', 'datos', 'bm.csv'))
C = {'PER': COBRE, 'COL': AZUL}; N = {'PER': 'Perú', 'COL': 'Colombia'}
fig, axs = plt.subplots(1, 2, figsize=(11, 4.7))
ax = axs[0]
for p in C:
    e = b[(b.pais == p) & (b.indicador == 'SE.TER.ENRR')][['anio', 'valor']].rename(columns={'valor': 'mat'})
    g = b[(b.pais == p) & (b.indicador == 'NY.GDP.PCAP.PP.KD')][['anio', 'valor']].rename(columns={'valor': 'pib'})
    m = e.merge(g, on='anio').sort_values('anio'); m['pib'] /= 1000
    ax.plot(m.pib, m.mat, color=C[p], lw=2.2 if p == 'PER' else 1.5, marker='o', ms=5, label=N[p])
    for r in (m.iloc[0], m.iloc[-1]): ax.annotate(str(int(r.anio)), (r.pib, r.mat), (6, -12 if p == 'COL' else 6), textcoords='offset points', fontsize=9.3, color=C[p])
ax.set_xlabel('PIB por habitante (miles de US$ de 2021, PPA)'); ax.set_ylabel('matrícula bruta en educación superior (%)'); ax.set_title('Más ingreso, más jóvenes en la educación superior', fontsize=11.5); ax.legend(loc='upper left'); ax.set_ylim(0, 95)
ax = axs[1]
for p in C:
    s = b[(b.pais == p) & (b.indicador == 'SL.UEM.1524.ZS')].sort_values('anio')
    ax.plot(s.anio, s.valor, color=C[p], lw=2.2 if p == 'PER' else 1.5, label=N[p])
    r = s.iloc[-1]; ax.annotate(f"{r.valor:.1f} %", (r.anio, r.valor), (6, 0), textcoords='offset points', va='center', fontsize=9.5, color=C[p])
ax.set_xlabel('año'); ax.set_ylabel('desempleo de 15 a 24 años (%)'); ax.set_title('Desempleo juvenil', fontsize=11.5); ax.set_ylim(0, None); ax.set_xlim(2000, 2027.5)
fig.tight_layout(rect=(0, .06, 1, 1)); guardar(fig, 'pronabec-7-contexto', 'Fuente: Banco Mundial (UNESCO, OIT, PIB per cápita PPA); años con dato disponible.')
