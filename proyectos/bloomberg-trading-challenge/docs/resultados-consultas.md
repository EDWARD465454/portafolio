# Resultados de las consultas (se generan con crear_base.py)

Datos reales de mercado 2024 (Yahoo Finance). Ejercicio de análisis; no son posiciones ni resultados de la competencia.

## Retorno, volatilidad y Sharpe por activo en 2024

```sql
-- Retorno, volatilidad y Sharpe por activo en 2024
SELECT simbolo, activo, clase, ROUND(retorno*100,1) AS retorno_pct, ROUND(volatilidad*100,1) AS vol_pct, ROUND(sharpe,2) AS sharpe FROM resumen ORDER BY sharpe DESC
```

| simbolo | activo | clase | retorno_pct | vol_pct | sharpe |
|---|---|---|---|---|---|
| NVDA | Nvidia | Acción | 178.9 | 52.5 | 3.33 |
| SPY | S&P 500 (ETF) | Índice | 25.6 | 12.6 | 1.65 |
| JPM | JPMorgan | Acción | 42.6 | 23.5 | 1.61 |
| GC=F | Oro (futuro) | Commodity | 27.4 | 15.3 | 1.47 |
| AAPL | Apple | Acción | 35.6 | 22.4 | 1.37 |
| MSFT | Microsoft | Acción | 14.5 | 20.0 | 0.48 |
| XOM | Exxon Mobil | Acción | 8.7 | 19.1 | 0.2 |
| SCCO | Southern Copper | Acción minera | 11.3 | 37.2 | 0.17 |
| HG=F | Cobre (futuro) | Commodity | 3.0 | 22.6 | -0.09 |
| CL=F | Petróleo WTI (futuro) | Commodity | 1.9 | 28.8 | -0.11 |
| FCX | Freeport-McMoRan | Acción minera | -8.4 | 34.9 | -0.38 |

## Mejor y peor día de cada acción minera y del cobre

```sql
-- Mejor y peor día de cada acción minera y del cobre
SELECT simbolo, MAX(ret) AS mejor_dia, MIN(ret) AS peor_dia FROM (SELECT p.simbolo, p.precio/LAG(p.precio) OVER (PARTITION BY p.simbolo ORDER BY p.fecha)-1 AS ret FROM precios p WHERE p.simbolo IN ('FCX','SCCO','HG=F')) GROUP BY simbolo
```

| simbolo | mejor_dia | peor_dia |
|---|---|---|
| FCX | 0.07930941830651728 | -0.06594258575344891 |
| HG=F | 0.04440497335701599 | -0.051230198854061326 |
| SCCO | 0.10057153621451786 | -0.07931460617316966 |

## Retorno mensual del cobre y de Freeport

```sql
-- Retorno mensual del cobre y de Freeport
SELECT substr(fecha,1,7) AS mes, ROUND((MAX(CASE WHEN simbolo='HG=F' THEN precio END)/MIN(CASE WHEN simbolo='HG=F' THEN precio END)-1)*100,1) AS rango_cobre_pct, ROUND((MAX(CASE WHEN simbolo='FCX' THEN precio END)/MIN(CASE WHEN simbolo='FCX' THEN precio END)-1)*100,1) AS rango_fcx_pct FROM precios WHERE simbolo IN ('HG=F','FCX') GROUP BY mes ORDER BY mes
```

| mes | rango_cobre_pct | rango_fcx_pct |
|---|---|---|
| 2024-01 | 4.7 | 12.2 |
| 2024-02 | 5.7 | 9.6 |
| 2024-03 | 7.0 | 26.7 |
| 2024-04 | 15.2 | 11.1 |
| 2024-05 | 13.9 | 12.5 |
| 2024-06 | 8.4 | 10.1 |
| 2024-07 | 14.7 | 17.3 |
| 2024-08 | 7.4 | 14.4 |
| 2024-09 | 14.1 | 29.8 |
| 2024-10 | 7.2 | 12.5 |
| 2024-11 | 10.2 | 13.8 |
| 2024-12 | 6.0 | 15.1 |

## Carteras: dentro y fuera de muestra

```sql
-- Carteras: dentro y fuera de muestra
SELECT tramo, cartera, ROUND(retorno*100,1) AS retorno_pct, ROUND(volatilidad*100,1) AS vol_pct, ROUND(sharpe,2) AS sharpe, ROUND(caida_maxima*100,1) AS caida_max_pct FROM carteras ORDER BY tramo, sharpe DESC
```

| tramo | cartera | retorno_pct | vol_pct | sharpe | caida_max_pct |
|---|---|---|---|---|---|
| 2024 completo (dentro de muestra) | Máximo Sharpe | 55.2 | 13.8 | 3.66 | -7.8 |
| 2024 completo (dentro de muestra) | Mínima varianza | 24.7 | 10.1 | 1.96 | -5.6 |
| 2024 completo (dentro de muestra) | S&P 500 (ETF) | 25.6 | 12.6 | 1.65 | -8.4 |
| 2024 completo (dentro de muestra) | Pesos iguales | 28.7 | 15.6 | 1.53 | -11.5 |
| jul–dic 2024 (fuera de muestra) | Máximo Sharpe (est. ene–jun) | 10.0 | 16.4 | 0.98 | -8.4 |
| jul–dic 2024 (fuera de muestra) | Mínima varianza (est. ene–jun) | 7.5 | 11.8 | 0.89 | -6.5 |
| jul–dic 2024 (fuera de muestra) | S&P 500 (ETF) | 7.4 | 14.3 | 0.73 | -8.4 |
| jul–dic 2024 (fuera de muestra) | Pesos iguales | -1.3 | 17.4 | -0.43 | -11.5 |
