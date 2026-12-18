-- Gini: Perú y Colombia en años seleccionados
SELECT anio, ROUND(peru,1) AS peru, ROUND(colombia,1) AS colombia FROM ancho WHERE indicador='SI.POV.GINI' AND anio IN (2000,2005,2010,2015,2020,2024) ORDER BY anio;
-- Desempleo juvenil (15-24 años, %): últimos cinco años con dato
SELECT anio, ROUND(peru,1) AS peru, ROUND(colombia,1) AS colombia FROM ancho WHERE indicador='SL.UEM.1524.ZS' AND peru IS NOT NULL ORDER BY anio DESC LIMIT 5;
-- Jóvenes que ni estudian ni trabajan (%): años con dato en ambos países, desde 2015
SELECT anio, ROUND(peru,1) AS peru, ROUND(colombia,1) AS colombia FROM ancho WHERE indicador='SL.UEM.NEET.ZS' AND anio>=2015 ORDER BY anio
