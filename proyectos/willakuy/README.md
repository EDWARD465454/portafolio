# Willakuy · aviso semanal contra incendios en Curahuasi

> «Willakuy» significa «aviso» en quechua. Propuesta finalista de **Data2AIChallenge 2.0** (Open Data Charter, con apoyo de The Patrick J. McGovern Foundation).

![Portada](../../img/cover/d2a.jpg)

## Estado del proyecto

| Parte | Estado |
|---|---|
| Propuesta y diseño del sistema | Hecho |
| Selección como finalista del reto (2026) | Hecho |
| Pitch virtual (equipo de 3 personas) | Hecho |
| Armado de las bases de datos | **En curso** (ver [`docs/diseno-de-la-base.md`](docs/diseno-de-la-base.md)) |
| Modelo de riesgo semanal | Pendiente: depende de la base (ver [`docs/enfoque-del-modelo.md`](docs/enfoque-del-modelo.md)) |
| Versión del aviso en quechua | En preparación |
| Selección final del reto | Pendiente |

**Todos los gráficos de esta carpeta usan datos sintéticos de ejemplo (semilla fija) y están rotulados así. No son resultados.** Sirven para mostrar la metodología y se reemplazarán por los reales cuando la base esté lista.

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

## Figuras de ejemplo (datos sintéticos)

| | |
|---|---|
| ![Semáforo](../../img/fig/willakuy-3-semaforo.png) | Un semáforo por semana durante seis temporadas simuladas. |
| ![Estacionalidad](../../img/fig/willakuy-2-estacionalidad.png) | Qué mes concentra el riesgo, con temporadas simuladas. |
| ![Modelo](../../img/fig/willakuy-4-modelo.png) | Cómo se evaluará el modelo: curva ROC e importancia de variables. |

## Herramientas previstas

Python · pandas · geopandas · scikit-learn · matplotlib.

## Estructura

```
willakuy/
├── README.md
├── codigo/figuras.py        # genera las 4 figuras de ejemplo
└── docs/
    ├── diseno-de-la-base.md
    └── enfoque-del-modelo.md
```

## Cómo reproducir las figuras

```bash
pip install numpy matplotlib pillow
python3 proyectos/willakuy/codigo/figuras.py
```

Las imágenes se guardan en `img/fig/`.

## Enlaces

- [Sitio del reto](https://data2aichallenge.org)
- [Open Data Charter](https://opendatacharter.org/)
- [Portafolio](https://edward465454.github.io/portafolio/)

*Autor del portafolio: Edu Mataqque Pinares.*
