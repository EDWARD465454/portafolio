"""Willakuy · crea datos/willakuy.sqlite a partir del CSV de focos VIIRS y ejecuta las consultas de docs/consultas.sql.
Uso: python3 proyectos/willakuy/codigo/crear_base.py"""
import os, sqlite3, pandas as pd
def md(r):
    f = lambda v: '' if pd.isna(v) else (f'{v:,.0f}' if isinstance(v, (int, float)) and float(v).is_integer() and abs(v) > 999 else str(v))
    return '\n'.join(['| ' + ' | '.join(r.columns) + ' |', '|' + '---|' * len(r.columns)] + ['| ' + ' | '.join(str(int(v)) if (c in ('anio','mes') and not pd.isna(v)) else f(v) for c, v in zip(r.columns, row)) + ' |' for row in r.itertuples(index=False)])
AQUI = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(AQUI, '..', 'datos'); DOCS = os.path.join(AQUI, '..', 'docs')
df = pd.read_csv(os.path.join(D, 'focos_viirs_apurimac_2013-2025.csv'), encoding='utf-8-sig')
ruta = os.path.join(D, 'willakuy.sqlite')
if os.path.exists(ruta): os.remove(ruta)
con = sqlite3.connect(ruta)
df.to_sql('focos', con, index=False)
con.executescript("""
CREATE INDEX ix_focos_distrito ON focos(distrito);
CREATE INDEX ix_focos_fecha ON focos(fecha_peru);
CREATE VIEW focos_mes AS SELECT distrito, CAST(substr(fecha_peru,1,4) AS INT) AS anio, CAST(substr(fecha_peru,6,2) AS INT) AS mes, COUNT(*) AS n FROM focos GROUP BY 1,2,3;
CREATE VIEW focos_distrito AS SELECT distrito, provincia, COUNT(*) AS n, SUM(confianza IN ('n','h')) AS n_nominal_alta FROM focos GROUP BY 1,2;
""")
con.commit()
consultas = open(os.path.join(DOCS, 'consultas.sql'), encoding='utf8').read().split(';')
out = ["# Resultados de las consultas (se generan con crear_base.py)\n"]
for q in [c.strip() for c in consultas if c.strip()]:
    titulo = q.splitlines()[0].lstrip('- ').strip()
    r = pd.read_sql_query(q, con)
    out.append(f"## {titulo}\n\n```sql\n{q}\n```\n\n{md(r)}\n")
con.close()
open(os.path.join(DOCS, 'resultados-consultas.md'), 'w', encoding='utf8').write('\n'.join(out))
print('base creada:', ruta, os.path.getsize(ruta) // 1024, 'KB')
