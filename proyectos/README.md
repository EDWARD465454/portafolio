# Proyectos

Cada carpeta es un proyecto con su propio README, código, documentación y figuras. Los gráficos se guardan en `img/fig/` y alimentan el [portafolio](https://edward465454.github.io/portafolio/).

| Proyecto | Qué es | Datos de los gráficos |
|---|---|---|
| [`willakuy/`](willakuy/) | Aviso semanal contra incendios en Curahuasi (Data2AIChallenge 2.0, finalista) | Reales: focos de calor NASA VIIRS 2013–2025 |
| [`cies/`](cies/) | Ensayo CIES: jóvenes, capacitación y empleo; contexto Perú vs Colombia | Reales (Banco Mundial) |
| [`puente-salud-grau/`](puente-salud-grau/) | Piloto de acompañamiento a familias rurales (Aspire Leaders Program) | Metas de diseño |
| [`las-bambas/`](las-bambas/) | Cifras públicas de la mina Las Bambas, con la fuente de cada una | Reales (informes de MMG y otras fuentes) |
| [`mentoria-pronabec/`](mentoria-pronabec/) | Mentoría a becarios (Talentos en Acción) | Cifras de la constancia |
| [`bloomberg-trading-challenge/`](bloomberg-trading-challenge/) | Análisis de acciones y commodities 2024: riesgo, correlaciones, frontera eficiente, prueba fuera de muestra (Bloomberg Global Trading Challenge) | Reales (Yahoo Finance 2024); no son resultados del equipo |

Willakuy, CIES, Las Bambas y trading incluyen una base SQLite (`datos/*.sqlite`) con consultas en `docs/consultas.sql` y sus resultados en `docs/resultados-consultas.md` (se crean con `codigo/crear_base.py`). Las Bambas tiene además su [página propia](https://edward465454.github.io/portafolio/las-bambas/). No hay scripts en R porque R no está disponible en el entorno de trabajo.

`comun/estilo.py` define el estilo compartido de los gráficos. Cada figura lleva una nota al pie que dice de dónde salen sus datos.

## Regla de honestidad

Lo que es resultado real se dice como real; lo que es ejemplo, simulación o diseño se rotula así en la imagen y en el README. Cada README tiene una tabla de estado con lo hecho, lo en curso y lo pendiente.

## Reproducir todo

```bash
pip install numpy matplotlib pillow
for p in willakuy cies las-bambas puente-salud-grau mentoria-pronabec bloomberg-trading-challenge; do
  python3 proyectos/$p/codigo/figuras.py
done
```
