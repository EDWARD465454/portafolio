# Resultados de las consultas (se generan con crear_base.py)

## Gini: Perú y Colombia en años seleccionados

```sql
-- Gini: Perú y Colombia en años seleccionados
SELECT anio, ROUND(peru,1) AS peru, ROUND(colombia,1) AS colombia FROM ancho WHERE indicador='SI.POV.GINI' AND anio IN (2000,2005,2010,2015,2020,2024) ORDER BY anio
```

| anio | peru | colombia |
|---|---|---|
| 2000 | 49.10 | 58.40 |
| 2005 | 50.40 | 53.90 |
| 2010 | 45.50 | 54.40 |
| 2015 | 43.40 | 52.00 |
| 2020 | 43.70 | 54.40 |
| 2024 | 40.10 | 54.40 |

## Desempleo juvenil (15-24 años, %): últimos cinco años con dato

```sql
-- Desempleo juvenil (15-24 años, %): últimos cinco años con dato
SELECT anio, ROUND(peru,1) AS peru, ROUND(colombia,1) AS colombia FROM ancho WHERE indicador='SL.UEM.1524.ZS' AND peru IS NOT NULL ORDER BY anio DESC LIMIT 5
```

| anio | peru | colombia |
|---|---|---|
| 2025 | 9.50 | 17.70 |
| 2024 | 9.70 | 19.40 |
| 2023 | 8.80 | 19.40 |
| 2022 | 7.70 | 21.00 |
| 2021 | 9.60 | 24.80 |

## Jóvenes que ni estudian ni trabajan (%): años con dato en ambos países, desde 2015

```sql
-- Jóvenes que ni estudian ni trabajan (%): años con dato en ambos países, desde 2015
SELECT anio, ROUND(peru,1) AS peru, ROUND(colombia,1) AS colombia FROM ancho WHERE indicador='SL.UEM.NEET.ZS' AND anio>=2015 ORDER BY anio
```

| anio | peru | colombia |
|---|---|---|
| 2015 | 18.60 | 21.10 |
| 2016 | 19.20 | 21.10 |
| 2017 | 17.40 | 21.80 |
| 2018 | 17.70 | 22.80 |
| 2019 | 16.90 | 23.90 |
| 2020 | 25.70 |  |
| 2021 | 22.70 | 27.30 |
| 2022 | 22.80 | 24.40 |
| 2023 |  | 23.30 |
| 2024 |  | 23.20 |
| 2025 |  | 22.00 |
