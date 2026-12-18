"""Descarga indicadores del Banco Mundial (Perú y Colombia) a ../datos/bm.csv."""
import csv, json, os, subprocess, time
IND = {'SI.POV.GINI': 'Índice de Gini', 'SL.UEM.1524.ZS': 'Desempleo juvenil (15-24, %)',
       'NY.GDP.PCAP.PP.KD': 'PIB per cápita (PPA, USD const. 2021)',
       'SL.UEM.NEET.ZS': 'Jóvenes que ni estudian ni trabajan (%)',
       'SE.TER.ENRR': 'Matrícula bruta en educación superior (%)'}
filas = []
for ind in IND:
    for pais in ('PER', 'COL'):
        datos = None
        for _ in range(5):
            r = subprocess.run(['curl', '-s', '-m', '30', f'https://api.worldbank.org/v2/country/{pais}/indicator/{ind}?format=json&per_page=100&date=2000:2025'], capture_output=True, text=True).stdout
            try: datos = json.loads(r)[1]; break
            except Exception: time.sleep(3)
        if not datos: print('FALLO', ind, pais); continue
        filas += [(ind, pais, int(x['date']), x['value']) for x in datos if x['value'] is not None]
        print(ind, pais, len(datos))
filas.sort()
SALIDA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'datos', 'bm.csv')
with open(SALIDA, 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['indicador', 'pais', 'anio', 'valor']); w.writerows(filas)
