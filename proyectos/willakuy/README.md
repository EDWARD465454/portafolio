# Willakuy · aviso semanal contra incendios en Curahuasi

> «Willakuy» significa «aviso» en quechua. Propuesta finalista de **Data2AIChallenge 2.0** (Open Data Charter, con apoyo de The Patrick J. McGovern Foundation).

![Portada](../../img/cover/d2a.jpg)

## Estado del proyecto

| Parte | Estado |
|---|---|
| Tema y territorio definidos (piloto Curahuasi, segundo distrito Huanipaca) | Hecho |
| Selección como finalista y pitch virtual (17 dic 2026) | Hecho |
| Base de detecciones de calor VIIRS 2013–2025 en Apurímac | **Hecho** ([`datos/`](datos/)) |
| Análisis: dónde y cuándo se concentra el fuego | **Hecho** (figuras abajo) |
| Base ampliada con clima, vegetación e historial de quemas | En curso (ver [`docs/diseno-de-la-base.md`](docs/diseno-de-la-base.md)) |
| Línea de base «solo calendario» (AUC 0.82) | **Hecho** |
| Modelo de riesgo semanal con clima y vegetación | Pendiente (ver [`docs/enfoque-del-modelo.md`](docs/enfoque-del-modelo.md)) |
| Prototipo: mapa de propagación y aviso semanal | Diseño; **aún no construido** |
| Versión del aviso en quechua | En preparación |
| Anuncio de los 12 equipos seleccionados | Enero 2027 |
| Mentoría (feb–jul 2027) y presentación presencial (ago 2027) | Si es seleccionado |

**Todavía no hay resultados del modelo.** Lo que sí hay es el análisis de los datos de focos de calor, abajo. Una detección es un punto de calor visto por satélite, no un incendio confirmado, y las quemas pequeñas pueden no verse.

## El problema

En zonas agrícolas como Curahuasi (provincia de Abancay, Apurímac; ubigeo 03100), las quemas para preparar el terreno pueden salirse de control y volverse incendios. Las familias no cuentan con una forma simple de saber en qué semanas el riesgo es mayor.

## La propuesta

Un aviso semanal, corto, en castellano y quechua, dirigido a las familias agricultoras, que indique el nivel de riesgo de la semana: **bajo, medio o alto**.

![Flujo](../../img/fig/willakuy-1-flujo.png)

1. **Datos abiertos** (clima, focos de calor, vegetación, historial de quemas).
2. **Base** unificada por distrito y semana.
3. **Modelo** que estima el riesgo semanal.
4. **Aviso** breve en castellano y quechua.
5. **Familias**, por SMS, WhatsApp o radio.

## Lo que muestran los datos (2013–2025, Apurímac)

- 11,006 detecciones; **Curahuasi es el distrito n.º 1 con 1,254** (592 entre 2020 y 2025), seguido de Huanipaca (782), Kishuara (532), Pichirhua (452) y Uranmarca (442).
- En Curahuasi, 91 % cae entre junio y octubre; en todo Apurímac, 84 % entre agosto y noviembre.
- Muy variable: 238 detecciones en Curahuasi en 2022, 13 en 2021, 25 en 2023.

| | |
|---|---|
| ![Distritos](../../img/fig/willakuy-5-distritos.png) | Distritos con más detecciones |
| ![Años](../../img/fig/willakuy-6-anios.png) | Curahuasi y Huanipaca año por año |
| ![Estación](../../img/fig/willakuy-7-estacion.png) | Porcentaje por mes |
| ![Calor](../../img/fig/willakuy-8-mapa-calor.png) | Curahuasi, mes por mes |

**Fuente y método:** NASA VIIRS 375 m vía Global Forest Watch (`nasa_viirs_fire_alerts`, v20240815, consultado el 16 de diciembre de 2026), cruzado con los límites distritales del INEI 2021. Detalle en la hoja «Fuentes y método» de [`datos/focos_viirs_apurimac_2013-2025.xlsx`](datos/focos_viirs_apurimac_2013-2025.xlsx). Es una reconstrucción independiente de la base: sus cifras pueden diferir de conteos hechos con otras reglas de satélite, confianza o cartografía.

## Línea de base: cuánto se anticipa solo con el calendario

![Línea de base](../../img/fig/willakuy-9-linea-base.png)

Para cada año se predijo qué semanas de Curahuasi tendrían al menos una detección usando solo lo ocurrido en los otros 12 años (validación dejando un año fuera; 676 semanas, 186 con foco). Resultado: **AUC 0.82** (0.74 a 0.95 según el año) y error de predicción (Brier) **0.145 frente a 0.199** sin calendario. En la temporada, las detecciones semanales están muy dispersas (varianza ≈ 21 veces el promedio). Un modelo con clima y vegetación tendrá que superar esta línea de base. Código en [`codigo/figuras.py`](codigo/figuras.py); frecuencias por semana en [`datos/linea_base_calendario.csv`](datos/linea_base_calendario.csv).

## Herramientas

Python · pandas · geopandas · scikit-learn · matplotlib.

## Estructura

```
willakuy/
├── README.md
├── datos/                   # focos VIIRS 2013-2025 (.csv y .xlsx con método)
├── codigo/figuras.py        # esquema del sistema y figuras de los datos
└── docs/
    ├── diseno-de-la-base.md
    └── enfoque-del-modelo.md
```

## Cómo reproducir el esquema

```bash
pip install numpy pandas matplotlib pillow
python3 proyectos/willakuy/codigo/figuras.py
```

Las imágenes se guardan en `img/fig/`.

## Enlaces

- [Sitio del reto](https://data2aichallenge.org)
- [Open Data Charter](https://opendatacharter.org/)
- [Portafolio](https://edward465454.github.io/portafolio/)

*Autor del portafolio: Edu Mataqque Pinares.*

## Robustez

La línea de base del calendario se repitió en Huanipaca y con distintos suavizados, con intervalos de confianza por bootstrap de años: [`docs/robustez.md`](docs/robustez.md), `codigo/robustez.py`.
