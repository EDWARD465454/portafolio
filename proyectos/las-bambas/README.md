# Las Bambas · cifras públicas de una mina de cobre en Apurímac

> Recopilación de cifras públicas de producción, finanzas, empleo y logística de la mina Las Bambas (Cotabambas y Grau, Apurímac), cada una con su fuente. Alimenta la sección «Las Bambas» del [portafolio](https://edward465454.github.io/portafolio/).

## Qué hay aquí

| Carpeta | Contenido |
|---|---|
| [`datos/`](datos/) | CSV con cada cifra y la fuente de cada fila |
| [`codigo/`](codigo/) | `figuras.py` (gráficos), `analisis.py` (cálculos) y `exportar_datos.py` (genera `lb-data.js`, que usa el sitio) |
| [`docs/`](docs/metodologia-y-fuentes.md) | Metodología, notas de lectura y lista de fuentes |

## Producción de cobre y molibdeno

![Producción anual](../../img/fig/lasbambas-1-produccion.png)

- La producción pasó de **330,227 t** (2016, año del inicio de la producción comercial) a un máximo de **453,749 t** en 2017.
- Cayó a **254,836 t** en 2022, un año con paralizaciones y bloqueos en la vía de transporte, y se recuperó a **410,834 t** en 2025, la segunda mayor de la serie.
- La guía de MMG para 2026 es de unas 400,000 t; entre enero y septiembre de 2026 acumula 310,484 t.

![Trimestres](../../img/fig/lasbambas-2-trimestres.png)

- En 2019 la logística de salida estuvo restringida más de 100 días y MMG estimó una pérdida de más de 20,000 t.
- El segundo trimestre de 2022 produjo solo 32,042 t, por un paro de más de 50 días.
- El cuarto trimestre de 2024 (106,119 t) fue el mejor desde 2019, con el inicio del minado en Chalcobamba.

## Ingresos, EBITDA y costo

![Finanzas](../../img/fig/lasbambas-3-finanzas.png)

- Ingresos de 2025: **US$ 4,447 M**; EBITDA: **US$ 2,831 M** (margen de 64 %).
- El costo C1 bajó de US$ 1.60 por libra (2023) a US$ 1.12 (2025); entre enero y septiembre de 2026 es de US$ 0.68 (no auditado).

## Análisis cuantitativo (cálculo propio)

![Análisis](../../img/fig/lasbambas-4-analisis.png)

A partir de las cifras de arriba, sin supuestos adicionales: crecimiento anual compuesto de la producción 2016–2025 (**2.5 %**), caída del pico de 2017 al valle de 2022 (**−43.8 %**), recuperación 2022–2025 (**+61.2 %**), EBITDA por tonelada de cobre (**US$ 3,481 en 2018 → US$ 6,891 en 2025**) y apalancamiento operativo en 2025 (**2.8 veces**: el EBITDA subió 77.6 % con 27.2 % más de producción). El salto de 2025 mezcla volumen, precios y un menor costo C1; con tres años con dato no se separa cada efecto. Detalle y límites en [`docs/analisis-cuantitativo.md`](docs/analisis-cuantitativo.md); código en [`codigo/analisis.py`](codigo/analisis.py); resultados en [`datos/derivados.csv`](datos/derivados.csv).

## Operación y comunidad

- **Mineral extraído en 2025:** 81.3 Mt, récord; **molido:** 53.4 Mt, récord.
- **Propiedad:** MMG Limited 62.5 %, CNIC 22.5 %, CITIC Metal 15 %.
- **Corredor de transporte:** más de 460 km en camión hasta Pillones (Arequipa) y luego por ferrocarril al puerto de Matarani; cruza 3 regiones, 4 provincias, 14 distritos y 49 comunidades.
- **Empleo (2019):** 5,791 empleos directos e indirectos, 1,396 locales (24 %). **Inversión social 2019:** US$ 16.05 M.

## Cómo reproducir

```bash
pip install numpy matplotlib pillow
python3 proyectos/las-bambas/codigo/figuras.py          # gráficos
python3 proyectos/las-bambas/codigo/exportar_datos.py   # actualiza lb-data.js para el sitio
```

## Estado y límites

| Parte | Estado |
|---|---|
| Producción, finanzas, empleo y logística con fuente | Hecho |
| Años sin dato en las fuentes revisadas (p. ej. molibdeno 2016, 2017 y 2020) | Se muestran como «s/d» |
| Titulares de prensa de la lista de fuentes marcados «lectura sugerida» | Por revisar a fondo |
| Reservas y vida útil más recientes | Pendiente: la cifra disponible es de junio de 2018 |

Más detalle en [`docs/metodologia-y-fuentes.md`](docs/metodologia-y-fuentes.md).
