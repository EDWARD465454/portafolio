# Puente Salud Grau · acompañamiento a familias rurales hasta su consulta médica

> Propuesta piloto diseñada en 2026, en la **cohorte 4 del Aspire Leaders Program**, para familias rurales de Progreso (provincia de Grau, Apurímac).

![Portada](../../img/cover/asp.jpg)

## Estado del proyecto

| Parte | Estado |
|---|---|
| Diseño de actividades, presupuesto e indicadores | Hecho |
| Piloto con familias | **No ejecutado** |
| Resultados | No existen todavía |

**Las cifras de esta carpeta son metas del diseño, no resultados.**

## El problema

Ir a una consulta médica especializada parece un solo paso, pero son cuatro, y en cada uno una familia puede quedarse atrás, sobre todo cuando el idioma o el transporte dificultan llegar a la atención.

![Recorrido](../../img/fig/grau-1-recorrido.svg)

## El piloto

- **Duración:** 3 meses.
- **Alcance:** hasta 30 familias.
- **Idiomas:** español y quechua.

| Actividad | Qué hace |
|---|---|
| Orientación | Sesiones y guías sencillas: adónde ir, qué documentos llevar y qué pasos seguir |
| Preparación | Apoyo con trámites, lista de verificación y recordatorios antes de la consulta |
| Transporte | Ayuda para organizar el traslado de familias con dificultades para llegar |
| Seguimiento | Contacto telefónico para registrar si asistieron y qué dificultades encontraron |

![Calendario](../../img/fig/grau-2-calendario.svg)

## Metas del diseño

![Metas](../../img/fig/grau-3-metas.svg)

| Indicador | Meta |
|---|---|
| Familias orientadas | hasta 30 |
| Asistencia a las citas | ≥ 70 % |
| Comprensión de documentos, lugar y pasos | ≥ 80 % |
| Satisfacción con el acompañamiento | ≥ 80 % |

Más detalle en [`docs/diseno-del-piloto.md`](docs/diseno-del-piloto.md).

## Aliados potenciales

Establecimiento de salud y coordinadores, municipalidad, líderes comunitarios, voluntarios y transportistas.

## Estructura

```
puente-salud-grau/
├── README.md
├── codigo/figuras.py          # genera las 3 figuras
└── docs/diseno-del-piloto.md
```

## Cómo reproducir las figuras

```bash
pip install numpy matplotlib pillow
python3 proyectos/puente-salud-grau/codigo/figuras.py
```

## Enlaces

- [Aspire Leaders Program](https://www.aspireleaders.org/)
- [Portafolio](https://edward465454.github.io/portafolio/)

## Contexto de salud

Médicos por 1,000 habitantes y gasto de bolsillo (Perú, Colombia y América Latina), con datos del Banco Mundial: `datos/contexto_salud_bm.csv`, `codigo/contexto.py`, figura `img/fig/grau-4-contexto.svg`. Son cifras nacionales.
