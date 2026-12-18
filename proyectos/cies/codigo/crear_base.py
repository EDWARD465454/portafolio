"""CIES · crea datos/cies.sqlite con los datos del Banco Mundial y ejecuta docs/consultas.sql."""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', '..', 'comun'))
from basedatos import crear
D = os.path.join(AQUI, '..', 'datos')
crear(os.path.join(D, 'cies.sqlite'), {'bm': os.path.join(D, 'bm.csv')},
      "CREATE VIEW ancho AS SELECT anio, indicador, MAX(CASE WHEN pais='PER' THEN valor END) AS peru, MAX(CASE WHEN pais='COL' THEN valor END) AS colombia FROM bm GROUP BY anio, indicador;",
      os.path.join(AQUI, '..', 'docs', 'consultas.sql'), os.path.join(AQUI, '..', 'docs', 'resultados-consultas.md'))
