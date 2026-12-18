"""CIES · cálculos con datos del Banco Mundial (datos/bm.csv): crecimiento del ingreso por persona,
cambio de la desigualdad y brecha entre Perú y Colombia. Salida: datos/derivados.csv y docs/analisis-bm.md.
Contexto del ensayo; no son sus hallazgos."""
import os
import numpy as np, pandas as pd
AQUI = os.path.dirname(os.path.abspath(__file__))
d = pd.read_csv(os.path.join(AQUI, '..', 'datos', 'bm.csv'))
def s(ind, pais): return d[(d.indicador == ind) & (d.pais == pais)].set_index('anio').valor.dropna()
g = {p: s('NY.GDP.PCAP.PP.KD', p) for p in ('PER', 'COL')}
gini = {p: s('SI.POV.GINI', p) for p in ('PER', 'COL')}
neet = {p: s('SL.UEM.NEET.ZS', p) for p in ('PER', 'COL')}
des = {p: s('SL.UEM.1524.ZS', p) for p in ('PER', 'COL')}
r = {}
for p in ('PER', 'COL'):
    a, b = 2000, int(g[p].index.max())
    r[f'cagr_ingreso_pc_{p}_{a}_{b}'] = (g[p][b] / g[p][a]) ** (1 / (b - a)) - 1
    r[f'gini_{p}_2000'] = gini[p][2000]; r[f'gini_{p}_ultimo'] = gini[p].iloc[-1]; r[f'gini_{p}_anio'] = gini[p].index[-1]
    r[f'desempleo_juvenil_{p}_prom_2015_2019'] = des[p].loc[2015:2019].mean()
    r[f'desempleo_juvenil_{p}_2020'] = des[p][2020]
    r[f'desempleo_juvenil_{p}_ultimo'] = des[p].iloc[-1]
    r[f'neet_{p}_ultimo'] = neet[p].iloc[-1]
r['razon_ingreso_pc_COL_sobre_PER_2000'] = g['COL'][2000] / g['PER'][2000]
r['razon_ingreso_pc_COL_sobre_PER_ultimo'] = g['COL'].iloc[-1] / g['PER'].iloc[-1]
r['razon_desempleo_juvenil_COL_sobre_PER_ultimo'] = des['COL'].iloc[-1] / des['PER'].iloc[-1]
out = pd.DataFrame({'indicador': list(r), 'valor': [round(float(v), 4) for v in r.values()]})
out.to_csv(os.path.join(AQUI, '..', 'datos', 'derivados.csv'), index=False)
print(out.to_string(index=False))
md = f"""# Cálculos con datos del Banco Mundial

Se reproducen con `python3 proyectos/cies/codigo/analisis.py` (resultados en `datos/derivados.csv`). Son contexto para el ensayo, no sus hallazgos.

| Indicador | Perú | Colombia |
|---|---|---|
| Crecimiento anual compuesto del ingreso por persona (PPA, 2000–{int(g['PER'].index.max())}) | {r['cagr_ingreso_pc_PER_2000_%d' % g['PER'].index.max()]*100:.1f} % | {r['cagr_ingreso_pc_COL_2000_%d' % g['COL'].index.max()]*100:.1f} % |
| Ingreso por persona, Colombia sobre Perú: 2000 → último año | {r['razon_ingreso_pc_COL_sobre_PER_2000']:.2f} → {r['razon_ingreso_pc_COL_sobre_PER_ultimo']:.2f} | |
| Gini 2000 → último dato | {r['gini_PER_2000']:.1f} → {r['gini_PER_ultimo']:.1f} | {r['gini_COL_2000']:.1f} → {r['gini_COL_ultimo']:.1f} |
| Desempleo juvenil, promedio 2015–2019 | {r['desempleo_juvenil_PER_prom_2015_2019']:.1f} % | {r['desempleo_juvenil_COL_prom_2015_2019']:.1f} % |
| Desempleo juvenil 2020 (año de la pandemia) | {r['desempleo_juvenil_PER_2020']:.1f} % | {r['desempleo_juvenil_COL_2020']:.1f} % |
| Jóvenes que ni estudian ni trabajan, último dato | {r['neet_PER_ultimo']:.1f} % | {r['neet_COL_ultimo']:.1f} % |

Lectura: el Perú creció más rápido que Colombia en ingreso por persona y redujo más la desigualdad, pero tener menos desempleo juvenil no implica menos jóvenes fuera del estudio y del trabajo (el porcentaje es parecido). Las series del Banco Mundial tienen años sin dato; no se interpolan.
"""
open(os.path.join(AQUI, '..', 'docs', 'analisis-bm.md'), 'w', encoding='utf8').write(md)
