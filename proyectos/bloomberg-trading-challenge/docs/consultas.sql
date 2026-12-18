-- Retorno, volatilidad y Sharpe por activo en 2024
SELECT simbolo, activo, clase, ROUND(retorno*100,1) AS retorno_pct, ROUND(volatilidad*100,1) AS vol_pct, ROUND(sharpe,2) AS sharpe FROM resumen ORDER BY sharpe DESC;
-- Mejor y peor día de cada acción minera y del cobre
SELECT simbolo, MAX(ret) AS mejor_dia, MIN(ret) AS peor_dia FROM (SELECT p.simbolo, p.precio/LAG(p.precio) OVER (PARTITION BY p.simbolo ORDER BY p.fecha)-1 AS ret FROM precios p WHERE p.simbolo IN ('FCX','SCCO','HG=F')) GROUP BY simbolo;
-- Retorno mensual del cobre y de Freeport
SELECT substr(fecha,1,7) AS mes, ROUND((MAX(CASE WHEN simbolo='HG=F' THEN precio END)/MIN(CASE WHEN simbolo='HG=F' THEN precio END)-1)*100,1) AS rango_cobre_pct, ROUND((MAX(CASE WHEN simbolo='FCX' THEN precio END)/MIN(CASE WHEN simbolo='FCX' THEN precio END)-1)*100,1) AS rango_fcx_pct FROM precios WHERE simbolo IN ('HG=F','FCX') GROUP BY mes ORDER BY mes;
-- Carteras: dentro y fuera de muestra
SELECT tramo, cartera, ROUND(retorno*100,1) AS retorno_pct, ROUND(volatilidad*100,1) AS vol_pct, ROUND(sharpe,2) AS sharpe, ROUND(caida_maxima*100,1) AS caida_max_pct FROM carteras ORDER BY tramo, sharpe DESC
