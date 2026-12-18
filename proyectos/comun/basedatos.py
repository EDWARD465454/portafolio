"""Utilidad común: crea una base SQLite desde CSV y ejecuta un archivo de consultas, guardando los resultados en Markdown."""
import os, sqlite3, pandas as pd

def md(r):
    f = lambda v: '' if pd.isna(v) else (f'{v:,.0f}' if isinstance(v, (int, float)) and float(v).is_integer() and abs(v) > 999 else (f'{v:,.2f}' if isinstance(v, float) else str(v)))
    return '\n'.join(['| ' + ' | '.join(r.columns) + ' |', '|' + '---|' * len(r.columns)] + ['| ' + ' | '.join(str(int(v)) if (c in ('anio','mes') and not pd.isna(v)) else f(v) for c, v in zip(r.columns, row)) + ' |' for row in r.itertuples(index=False)])

def crear(ruta_db, csvs, vistas, consultas_sql, salida_md):
    if os.path.exists(ruta_db): os.remove(ruta_db)
    con = sqlite3.connect(ruta_db)
    for nombre, ruta in csvs.items():
        pd.read_csv(ruta, encoding='utf-8-sig').to_sql(nombre, con, index=False)
    con.executescript(vistas); con.commit()
    out = ["# Resultados de las consultas (se generan con crear_base.py)\n"]
    for q in [c.strip() for c in open(consultas_sql, encoding='utf8').read().split(';') if c.strip()]:
        titulo = q.splitlines()[0].lstrip('- ').strip()
        out.append(f"## {titulo}\n\n```sql\n{q}\n```\n\n{md(pd.read_sql_query(q, con))}\n")
    con.close()
    open(salida_md, 'w', encoding='utf8').write('\n'.join(out))
    print('base creada:', ruta_db, os.path.getsize(ruta_db) // 1024, 'KB')
