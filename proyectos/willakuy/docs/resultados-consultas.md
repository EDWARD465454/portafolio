# Resultados de las consultas (se generan con crear_base.py)

## Los diez distritos con más detecciones

```sql
-- Los diez distritos con más detecciones
SELECT distrito, provincia, n, n_nominal_alta FROM focos_distrito ORDER BY n DESC LIMIT 10
```

| distrito | provincia | n | n_nominal_alta |
|---|---|---|---|
| Curahuasi | Abancay | 1,254 | 1,136 |
| Huanipaca | Abancay | 782 | 695 |
| Kishuara | Andahuaylas | 532 | 470 |
| Pichirhua | Abancay | 452 | 413 |
| Uranmarca | Chincheros | 442 | 381 |
| Pacobamba | Andahuaylas | 412 | 392 |
| Huancarama | Andahuaylas | 340 | 319 |
| Tambobamba | Cotabambas | 321 | 287 |
| Ocobamba | Chincheros | 320 | 298 |
| Lambrama | Abancay | 312 | 268 |

## Curahuasi y Huanipaca: detecciones por año

```sql
-- Curahuasi y Huanipaca: detecciones por año
SELECT anio, SUM(CASE WHEN distrito='Curahuasi' THEN n END) AS curahuasi, SUM(CASE WHEN distrito='Huanipaca' THEN n END) AS huanipaca FROM focos_mes WHERE distrito IN ('Curahuasi','Huanipaca') GROUP BY anio ORDER BY anio
```

| anio | curahuasi | huanipaca |
|---|---|---|
| 2013 | 105 | 41 |
| 2014 | 94 | 33 |
| 2015 | 53 | 84 |
| 2016 | 70 | 80 |
| 2017 | 78 | 9 |
| 2018 | 53 | 24 |
| 2019 | 209 | 47 |
| 2020 | 181 | 255 |
| 2021 | 13 | 34 |
| 2022 | 238 | 71 |
| 2023 | 25 | 25 |
| 2024 | 99 | 49 |
| 2025 | 36 | 30 |

## Curahuasi: detecciones por mes (todos los años)

```sql
-- Curahuasi: detecciones por mes (todos los años)
SELECT mes, SUM(n) AS detecciones FROM focos_mes WHERE distrito='Curahuasi' GROUP BY mes ORDER BY mes
```

| mes | detecciones |
|---|---|
| 1 | 1 |
| 3 | 9 |
| 4 | 9 |
| 5 | 7 |
| 6 | 125 |
| 7 | 102 |
| 8 | 305 |
| 9 | 323 |
| 10 | 285 |
| 11 | 76 |
| 12 | 12 |

## Potencia radiativa (FRP, MW) en Curahuasi: promedio y máximo por año

```sql
-- Potencia radiativa (FRP, MW) en Curahuasi: promedio y máximo por año
SELECT substr(fecha_peru,1,4) AS anio, ROUND(AVG(frp_mw),1) AS frp_promedio, ROUND(MAX(frp_mw),1) AS frp_maximo FROM focos WHERE distrito='Curahuasi' GROUP BY 1 ORDER BY 1
```

| anio | frp_promedio | frp_maximo |
|---|---|---|
| 2013 | 6.6 | 42.1 |
| 2014 | 18.7 | 174.9 |
| 2015 | 7.7 | 25.4 |
| 2016 | 8.0 | 41.8 |
| 2017 | 14.2 | 133.5 |
| 2018 | 5.4 | 26.3 |
| 2019 | 9.1 | 94.5 |
| 2020 | 12.4 | 89.8 |
| 2021 | 4.7 | 8.7 |
| 2022 | 9.9 | 52.0 |
| 2023 | 8.5 | 20.9 |
| 2024 | 8.0 | 36.6 |
| 2025 | 8.8 | 19.7 |
