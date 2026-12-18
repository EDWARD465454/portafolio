-- Los diez distritos con más detecciones
SELECT distrito, provincia, n, n_nominal_alta FROM focos_distrito ORDER BY n DESC LIMIT 10;
-- Curahuasi y Huanipaca: detecciones por año
SELECT anio, SUM(CASE WHEN distrito='Curahuasi' THEN n END) AS curahuasi, SUM(CASE WHEN distrito='Huanipaca' THEN n END) AS huanipaca FROM focos_mes WHERE distrito IN ('Curahuasi','Huanipaca') GROUP BY anio ORDER BY anio;
-- Curahuasi: detecciones por mes (todos los años)
SELECT mes, SUM(n) AS detecciones FROM focos_mes WHERE distrito='Curahuasi' GROUP BY mes ORDER BY mes;
-- Potencia radiativa (FRP, MW) en Curahuasi: promedio y máximo por año
SELECT substr(fecha_peru,1,4) AS anio, ROUND(AVG(frp_mw),1) AS frp_promedio, ROUND(MAX(frp_mw),1) AS frp_maximo FROM focos WHERE distrito='Curahuasi' GROUP BY 1 ORDER BY 1
