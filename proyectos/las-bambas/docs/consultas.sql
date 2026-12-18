-- Producción anual de cobre y variación frente al año anterior
SELECT anio, cobre_t, var_pct FROM produccion_cambio ORDER BY anio;
-- Producción trimestral: total y trimestre más bajo por año
SELECT anio, SUM(cobre_t) AS total_t, MIN(cobre_t) AS trimestre_minimo_t, COUNT(*) AS trimestres FROM produccion_trimestral GROUP BY anio ORDER BY anio;
-- Margen EBITDA y EBITDA por tonelada de cobre en los años con cifra
SELECT f.anio, f.ingresos_musd, f.ebitda_musd, ROUND(100.0*f.ebitda_musd/f.ingresos_musd,1) AS margen_pct, ROUND(f.ebitda_musd*1e6/p.cobre_t) AS ebitda_por_t_usd, f.costo_c1_usd_lb FROM financiero f JOIN produccion_anual p USING(anio) WHERE f.ingresos_musd IS NOT NULL ORDER BY f.anio
