# CIES · Jóvenes, capacitación y primer empleo (Perú vs Colombia)

> Ensayo presentado al **VII Concurso Nacional de Ensayos del CIES** (Consorcio de Investigación Económica y Social). Pregunta de la edición: *¿Qué necesita el Perú para alcanzar una prosperidad compartida hacia el 2031?*

![Portada](../../img/cover/cies.jpg)

## Estado del proyecto

| Parte | Estado |
|---|---|
| Ensayo presentado (23 nov 2026) y finalista | Hecho |
| Texto completo del ensayo con referencias | **Hecho**: [`docs/ensayo.md`](docs/ensayo.md) y [`docs/ensayo-cies-2026.docx`](docs/ensayo-cies-2026.docx) |
| Contexto con datos reales del Banco Mundial | Hecho |
| Piloto propuesto | Sin ejecutar (es una propuesta de política) |

**Los gráficos de abajo son contexto con datos reales del Banco Mundial. No son los resultados del ensayo.**

## El ensayo

**«Más allá de los doce meses: persistencia formal e inclusión en la capacitación juvenil».** El indicador presupuestal 3691 del MEF solo registra el ingreso a planilla en los doce meses posteriores al curso, no cuánto dura ese empleo. A partir de la evaluación de Projoven (mejoras iniciales que no perduraron), la experiencia de Jóvenes en Acción en Colombia y una revisión de 207 estudios, propongo medir en un piloto los meses de empleo formal del segundo año y, si se valida, incorporarlos a «resultados previos» de Jóvenes Productivos, pesando más la persistencia con jóvenes de mayores barreras. Lectura completa en [`docs/ensayo.md`](docs/ensayo.md).

## Cálculos propios

Crecimiento anual del ingreso por persona 2000–2025 (Perú 3.0 %, Colombia 2.2 %), cambio del Gini y razón de desempleo juvenil, en [`docs/analisis-bm.md`](docs/analisis-bm.md); código en [`codigo/analisis.py`](codigo/analisis.py).

## Datos

Banco Mundial, Indicadores del Desarrollo Mundial, descargados con la API pública en diciembre de 2026. Detalle en [`docs/fuentes-y-notas.md`](docs/fuentes-y-notas.md). Los datos crudos están en [`datos/bm.csv`](datos/bm.csv).

## Lo que muestran los datos

![Desigualdad y PIB](../../img/fig/cies-1-desigualdad-pib.png)

- **Desigualdad (Gini):** el Perú bajó de 49.1 (2000) a 40.1 (2024); Colombia pasó de 58.4 a 54.4.
- **Ingreso por persona** (PPA, USD constantes 2021): ambos crecieron; en 2025, Colombia 18,766 y Perú 16,079.

![Jóvenes](../../img/fig/cies-2-jovenes.png)

- **Desempleo juvenil** (15–24 años, estimación modelada de la OIT) en 2025: Perú 9.5 %, Colombia 17.7 %.
- **Jóvenes que ni estudian ni trabajan:** Perú 22.8 % (2022, último dato) y Colombia 22.0 % (2025). Un desempleo juvenil menor no implica menos jóvenes fuera del estudio y del trabajo.

![Educación superior](../../img/fig/cies-3-comparacion.png)

- **Matrícula bruta en educación superior** en 2024: Perú 83.2 %, Colombia 57.7 %. La serie del Perú tiene pocos años con dato (las líneas rectas unen años con dato) y la matrícula bruta puede superar 100 %, por lo que se lee como tendencia.

## Estructura

```
cies/
├── README.md
├── datos/bm.csv                  # series descargadas
├── codigo/bajar_datos.py         # descarga desde la API del Banco Mundial
├── codigo/figuras.py             # genera las 3 figuras
└── docs/fuentes-y-notas.md
```

## Cómo reproducir

```bash
pip install numpy matplotlib pillow
python3 proyectos/cies/codigo/bajar_datos.py   # opcional: vuelve a descargar los datos
python3 proyectos/cies/codigo/figuras.py
```

## Enlaces

- [CIES](https://cies.org.pe/)
- [Datos del Banco Mundial](https://data.worldbank.org/)
- [Portafolio](https://edward465454.github.io/portafolio/)

## Tendencias con intervalos

Regresión log-lineal del ingreso por persona por tramos (Perú y Colombia) con intervalo de confianza 95 %: [`docs/robustez.md`](docs/robustez.md), `codigo/robustez.py`.
