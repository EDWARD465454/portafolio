"""Trading 2024 · crea datos/trading.sqlite desde los CSV y ejecuta docs/consultas.sql.
Uso: python3 proyectos/bloomberg-trading-challenge/codigo/crear_base.py"""
import os, sqlite3, pandas as pd
AQUI = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(AQUI, '..', 'datos'); DOCS = os.path.join(AQUI, '..', 'docs')
def md(r):
    return '\n'.join(['| ' + ' | '.join(r.columns) + ' |', '|' + '---|' * len(r.columns)] + ['| ' + ' | '.join('' if pd.isna(v) else str(v) for v in row) + ' |' for row in r.itertuples(index=False)])
p = pd.read_csv(os.path.join(D, 'precios_2024.csv')).melt(id_vars='fecha', var_name='simbolo', value_name='precio').dropna()
ruta = os.path.join(D, 'trading.sqlite')
if os.path.exists(ruta): os.remove(ruta)
con = sqlite3.connect(ruta)
p.to_sql('precios', con, index=False)
pd.read_csv(os.path.join(D, 'resumen_activos_2024.csv')).to_sql('resumen', con, index=False)
pd.read_csv(os.path.join(D, 'carteras_2024.csv')).to_sql('carteras', con, index=False)
pd.read_csv(os.path.join(D, 'pesos_carteras.csv')).to_sql('pesos', con, index=False)
con.execute('CREATE INDEX ix_p ON precios(simbolo, fecha)'); con.commit()
out = ["# Resultados de las consultas (se generan con crear_base.py)\n\nDatos reales de mercado 2024 (Yahoo Finance). Ejercicio de análisis; no son posiciones ni resultados de la competencia.\n"]
for q in [c.strip() for c in open(os.path.join(DOCS, 'consultas.sql'), encoding='utf8').read().split(';\n') if c.strip()]:
    q = q.rstrip(';')
    out.append(f"## {q.splitlines()[0].lstrip('- ').strip()}\n\n```sql\n{q}\n```\n\n{md(pd.read_sql_query(q, con))}\n")
con.close()
open(os.path.join(DOCS, 'resultados-consultas.md'), 'w', encoding='utf8').write('\n'.join(out))
print('ok', os.path.getsize(ruta)//1024, 'KB')
