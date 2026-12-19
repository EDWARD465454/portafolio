"""Las Bambas · análisis cuantitativo con las cifras publicadas por MMG (datos/*.csv).
Calcula, sin supuestos adicionales: crecimiento y caída acumulada de la producción, volatilidad
interanual, margen EBITDA, EBITDA por tonelada de cobre y apalancamiento operativo.
Salida: datos/derivados.csv, docs/analisis-cuantitativo.md y img/fig/lasbambas-4-analisis.svg."""
import os, sys
import numpy as np, pandas as pd
import matplotlib.pyplot as plt
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', '..', 'comun'))
from estilo import *

D = os.path.join(AQUI, '..', 'datos')
p = pd.read_csv(os.path.join(D, 'produccion_anual.csv')).set_index('anio')
f = pd.read_csv(os.path.join(D, 'financiero.csv')).set_index('anio')
t = pd.read_csv(os.path.join(D, 'produccion_trimestral.csv'))
cu = p['cobre_t']

r = {}
r['cagr_2016_2025'] = (cu[2025] / cu[2016]) ** (1 / 9) - 1
r['pico_2017_t'] = cu[2017]
r['valle_2022_t'] = cu[2022]
r['caida_pico_a_valle'] = cu[2022] / cu[2017] - 1
r['recuperacion_2022_2025'] = cu[2025] / cu[2022] - 1
r['2025_vs_pico_2017'] = cu[2025] / cu[2017] - 1
yoy = cu.pct_change().dropna()
r['volatilidad_interanual'] = yoy.std(ddof=1)
r['variacion_2024_2025_prod'] = cu[2025] / cu[2024] - 1
for a in (2018, 2024, 2025):
    r[f'margen_ebitda_{a}'] = f.loc[a, 'ebitda_musd'] / f.loc[a, 'ingresos_musd']
    r[f'ebitda_por_t_cobre_usd_{a}'] = f.loc[a, 'ebitda_musd'] * 1e6 / cu[a]
    r[f'ingreso_por_t_cobre_usd_{a}'] = f.loc[a, 'ingresos_musd'] * 1e6 / cu[a]
r['variacion_2024_2025_ebitda'] = f.loc[2025, 'ebitda_musd'] / f.loc[2024, 'ebitda_musd'] - 1
r['apalancamiento_operativo_2025'] = r['variacion_2024_2025_ebitda'] / r['variacion_2024_2025_prod']
qq = t[t.anio.isin([2019, 2022, 2024])].groupby('anio').cobre_t
r['cv_trimestral_2019'] = qq.std(ddof=1)[2019] / qq.mean()[2019]
r['cv_trimestral_2022'] = qq.std(ddof=1)[2022] / qq.mean()[2022]
r['cv_trimestral_2024'] = qq.std(ddof=1)[2024] / qq.mean()[2024]
out = pd.DataFrame({'indicador': list(r), 'valor': [round(float(v), 4) for v in r.values()]})
out.to_csv(os.path.join(D, 'derivados.csv'), index=False)
print(out.to_string(index=False))

# Figura: índice de producción (2017 = 100) y EBITDA por tonelada
aplicar()
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4.8), gridspec_kw={'width_ratios': [1.5, 1]})
idx = cu / cu[2017] * 100
a1.plot(idx.index, idx.values, color=AZUL, lw=2.4, marker='o', ms=5, zorder=3)
a1.axhline(100, color=ARENA, ls=(0, (4, 3)), lw=1)
a1.annotate(f"2022: {idx[2022]:.0f}\n({r['caida_pico_a_valle']*100:.0f} % desde el pico)", (2022, idx[2022]), (2019.1, 52), color=COBRE, fontsize=9.5,
            arrowprops=dict(arrowstyle='-', color=COBRE))
a1.annotate(f"2025: {idx[2025]:.0f}", (2025, idx[2025]), (2024.3, 100), color=AZUL, fontsize=9.5, ha='center')
a1.set_ylim(40, 112); a1.set_title("Producción de cobre (2017 = 100)"); a1.set_xticks(range(2016, 2026, 1))
a1.tick_params(axis='x', labelsize=8.5)
ys = [2018, 2024, 2025]; vals = [r[f'ebitda_por_t_cobre_usd_{a}'] for a in ys]
a2.bar([str(a) for a in ys], vals, color=[ARENA, ARENA, AZUL], width=.58, zorder=3)
for i, v in enumerate(vals): a2.text(i, v + 120, f"{v:,.0f}", ha='center', fontsize=10, fontweight='bold')
a2.set_title("EBITDA por tonelada de cobre (US$)"); a2.set_ylim(0, 8200); a2.grid(axis='x', visible=False)
fig.tight_layout(rect=(0, .05, 1, 1))
guardar(fig, "lasbambas-4-analisis", "Fuente: MMG (informes anuales y de producción). Cálculo propio: codigo/analisis.py.")

md = f"""# Análisis cuantitativo de Las Bambas

Cálculos propios sobre las cifras que MMG publica (ver `datos/` y `docs/metodologia-y-fuentes.md`). Se reproducen con `python3 proyectos/las-bambas/codigo/analisis.py`; los valores están en `datos/derivados.csv`.

| Indicador | Valor |
|---|---|
| Producción de cobre, crecimiento anual compuesto 2016–2025 | {r['cagr_2016_2025']*100:.1f} % |
| Caída del pico (2017: {cu[2017]:,} t) al valle (2022: {cu[2022]:,} t) | {r['caida_pico_a_valle']*100:.1f} % |
| Recuperación de 2022 a 2025 ({cu[2025]:,} t) | +{r['recuperacion_2022_2025']*100:.1f} % |
| 2025 frente al pico de 2017 | {r['2025_vs_pico_2017']*100:+.1f} % |
| Volatilidad interanual (desv. estándar de la variación anual) | {r['volatilidad_interanual']*100:.1f} puntos |
| Margen EBITDA 2018 / 2024 / 2025 | {r['margen_ebitda_2018']*100:.0f} % / {r['margen_ebitda_2024']*100:.0f} % / {r['margen_ebitda_2025']*100:.0f} % |
| EBITDA por tonelada de cobre 2018 / 2024 / 2025 (US$) | {r['ebitda_por_t_cobre_usd_2018']:,.0f} / {r['ebitda_por_t_cobre_usd_2024']:,.0f} / {r['ebitda_por_t_cobre_usd_2025']:,.0f} |
| 2024→2025: producción {r['variacion_2024_2025_prod']*100:+.1f} %, EBITDA {r['variacion_2024_2025_ebitda']*100:+.1f} % | apalancamiento operativo ≈ {r['apalancamiento_operativo_2025']:.1f} veces |

## Cómo leerlo

- La producción pasó por un valle profundo entre 2017 y 2022 y en 2025 volvió a un nivel cercano al pico.
- El EBITDA subió mucho más que la producción en 2025: una parte del salto viene del volumen y otra de los precios y del menor costo C1 (1.51 → 1.12 US$/lb). Con tres años con dato no se puede separar cada efecto; no se afirma causalidad.
- Los ingresos de MMG incluyen subproductos (molibdeno, oro, plata), por eso «ingreso por tonelada de cobre» no es un precio del cobre.
- Hay años sin dato en las fuentes revisadas (p. ej., finanzas 2019–2022): no se interpolan.
"""
open(os.path.join(AQUI, '..', 'docs', 'analisis-cuantitativo.md'), 'w', encoding='utf8').write(md)
