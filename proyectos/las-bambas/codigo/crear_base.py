"""Las Bambas · crea datos/las-bambas.sqlite con todos los CSV y ejecuta docs/consultas.sql."""
import os, sys, glob
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', '..', 'comun')); sys.path.insert(0, AQUI)
from basedatos import crear
D = os.path.join(AQUI, '..', 'datos')
csvs = {os.path.basename(p)[:-4]: p for p in glob.glob(os.path.join(D, '*.csv')) if not p.endswith('derivados.csv')}
crear(os.path.join(D, 'las-bambas.sqlite'), csvs,
      "CREATE VIEW produccion_cambio AS SELECT anio, cobre_t, ROUND(100.0*(cobre_t-LAG(cobre_t) OVER (ORDER BY anio))/LAG(cobre_t) OVER (ORDER BY anio),1) AS var_pct FROM produccion_anual;",
      os.path.join(AQUI, '..', 'docs', 'consultas.sql'), os.path.join(AQUI, '..', 'docs', 'resultados-consultas.md'))
