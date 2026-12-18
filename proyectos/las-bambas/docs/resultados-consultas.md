# Resultados de las consultas (se generan con crear_base.py)

## Producción anual de cobre y variación frente al año anterior

```sql
-- Producción anual de cobre y variación frente al año anterior
SELECT anio, cobre_t, var_pct FROM produccion_cambio ORDER BY anio
```

| anio | cobre_t | var_pct |
|---|---|---|
| 2016 | 330,227 |  |
| 2017 | 453,749 | 37.40 |
| 2018 | 385,299 | -15.10 |
| 2019 | 382,518 | -0.70 |
| 2020 | 311,020 | -18.70 |
| 2021 | 290,097 | -6.70 |
| 2022 | 254,836 | -12.20 |
| 2023 | 302,033 | 18.50 |
| 2024 | 322,912 | 6.90 |
| 2025 | 410,834 | 27.20 |

## Producción trimestral: total y trimestre más bajo por año

```sql
-- Producción trimestral: total y trimestre más bajo por año
SELECT anio, SUM(cobre_t) AS total_t, MIN(cobre_t) AS trimestre_minimo_t, COUNT(*) AS trimestres FROM produccion_trimestral GROUP BY anio ORDER BY anio
```

| anio | total_t | trimestre_minimo_t | trimestres |
|---|---|---|---|
| 2019 | 382,517 | 84,373 | 4 |
| 2022 | 254,836 | 32,042 | 4 |
| 2024 | 322,912 | 56,025 | 4 |
| 2025 | 200,197 | 97,322 | 2 |
| 2026 | 310,484 | 100,289 | 3 |

## Margen EBITDA y EBITDA por tonelada de cobre en los años con cifra

```sql
-- Margen EBITDA y EBITDA por tonelada de cobre en los años con cifra
SELECT f.anio, f.ingresos_musd, f.ebitda_musd, ROUND(100.0*f.ebitda_musd/f.ingresos_musd,1) AS margen_pct, ROUND(f.ebitda_musd*1e6/p.cobre_t) AS ebitda_por_t_usd, f.costo_c1_usd_lb FROM financiero f JOIN produccion_anual p USING(anio) WHERE f.ingresos_musd IS NOT NULL ORDER BY f.anio
```

| anio | ingresos_musd | ebitda_musd | margen_pct | ebitda_por_t_usd | costo_c1_usd_lb |
|---|---|---|---|---|---|
| 2018 | 2,578.60 | 1,341.20 | 52.00 | 3,481 | 1.18 |
| 2024 | 2,977.60 | 1,594.30 | 53.50 | 4,937 | 1.51 |
| 2025 | 4,447 | 2,831.20 | 63.70 | 6,891 | 1.12 |
