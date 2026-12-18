# CIES · Jóvenes, capacitación y primer empleo (Perú vs Colombia)

> Ensayo presentado al **VII Concurso Nacional de Ensayos del CIES** (Consorcio de Investigación Económica y Social). Pregunta de la edición: *¿Qué necesita el Perú para alcanzar una prosperidad compartida hacia el 2031?*

![Portada](../../img/cover/cies.jpg)

## Estado del proyecto

| Parte | Estado |
|---|---|
| Ensayo presentado (finalista, 2026) | Hecho |
| Contexto con datos reales del Banco Mundial (esta carpeta) | Hecho |
| Resumen de hallazgos del ensayo en lenguaje sencillo | **Pendiente** |
| Ensayo completo en esta carpeta | Pendiente |

**Los gráficos son contexto con datos reales del Banco Mundial. No son los resultados del ensayo.**

## Mi ángulo

Analicé las políticas de capacitación laboral juvenil y propuse un piloto para mejorar la transición de los jóvenes hacia un empleo productivo.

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
