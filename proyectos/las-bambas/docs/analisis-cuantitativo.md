# Análisis cuantitativo de Las Bambas

Cálculos propios sobre las cifras que MMG publica (ver `datos/` y `docs/metodologia-y-fuentes.md`). Se reproducen con `python3 proyectos/las-bambas/codigo/analisis.py`; los valores están en `datos/derivados.csv`.

| Indicador | Valor |
|---|---|
| Producción de cobre, crecimiento anual compuesto 2016–2025 | 2.5 % |
| Caída del pico (2017: 453,749 t) al valle (2022: 254,836 t) | -43.8 % |
| Recuperación de 2022 a 2025 (410,834 t) | +61.2 % |
| 2025 frente al pico de 2017 | -9.5 % |
| Volatilidad interanual (desv. estándar de la variación anual) | 19.9 puntos |
| Margen EBITDA 2018 / 2024 / 2025 | 52 % / 54 % / 64 % |
| EBITDA por tonelada de cobre 2018 / 2024 / 2025 (US$) | 3,481 / 4,937 / 6,891 |
| 2024→2025: producción +27.2 %, EBITDA +77.6 % | apalancamiento operativo ≈ 2.8 veces |

## Cómo leerlo

- La producción pasó por un valle profundo entre 2017 y 2022 y en 2025 volvió a un nivel cercano al pico.
- El EBITDA subió mucho más que la producción en 2025: una parte del salto viene del volumen y otra de los precios y del menor costo C1 (1.51 → 1.12 US$/lb). Con tres años con dato no se puede separar cada efecto; no se afirma causalidad.
- Los ingresos de MMG incluyen subproductos (molibdeno, oro, plata), por eso «ingreso por tonelada de cobre» no es un precio del cobre.
- Hay años sin dato en las fuentes revisadas (p. ej., finanzas 2019–2022): no se interpolan.
