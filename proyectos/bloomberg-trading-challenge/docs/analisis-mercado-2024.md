# Análisis de mercado 2024: activos, commodities y carteras

Análisis con **datos reales de mercado de 2024** (Yahoo Finance, precios ajustados; 252 días de negociación). Se reproduce con `python3 proyectos/bloomberg-trading-challenge/codigo/bajar_datos.py` y `analisis.py`. 

## Método

- Retornos diarios simples; anualización con 252 días. Tasa libre de riesgo: promedio de 2024 de la letra del Tesoro a 13 semanas (^IRX), 4.95 %.
- Sharpe = (retorno anualizado − tasa libre) / volatilidad anual. Caída máxima = peor descenso desde un máximo previo.
- Carteras de solo posiciones largas, con tope de 25 % por activo, sobre 20 activos: 7 acciones (Apple, Microsoft, Nvidia, JPMorgan, Exxon, Freeport, Southern Copper), ETF de Perú y de mercados emergentes, bonos del Tesoro de largo plazo, metales (cobre, oro, plata), energía (petróleo, gas natural) y agricultura (maíz, soya, trigo, café, cacao) WTI.
- Frontera eficiente y carteras de mínima varianza y máximo Sharpe con optimización (SLSQP).
- **Prueba fuera de muestra:** los pesos se estiman con enero–junio y se evalúan en julio–diciembre.

## Activos

| Activo | Clase | Retorno 2024 | Volatilidad anual | Sharpe | Caída máxima | Beta vs S&P 500 | Correlación con cobre |
|---|---|---|---|---|---|---|---|
| Apple | Acción | 35.6 % | 22.4 % | 1.37 | -15.4 % | 0.96 | 0.13 |
| Microsoft | Acción | 14.5 % | 19.9 % | 0.48 | -15.5 % | 1.19 | 0.07 |
| Nvidia | Acción | 178.9 % | 52.5 % | 3.33 | -27.0 % | 2.65 | 0.17 |
| JPMorgan | Acción | 42.6 % | 23.5 % | 1.61 | -10.1 % | 0.81 | -0.06 |
| Exxon Mobil | Acción | 8.7 % | 19.1 % | 0.20 | -15.1 % | 0.20 | 0.20 |
| Freeport-McMoRan | Acción minera | -8.4 % | 34.9 % | -0.38 | -30.2 % | 1.18 | 0.71 |
| Southern Copper | Acción minera | 11.3 % | 37.2 % | 0.17 | -27.8 % | 1.15 | 0.70 |
| Perú (ETF) | Renta variable global | 22.9 % | 20.0 % | 0.90 | -12.4 % | 0.69 | 0.63 |
| Mercados emergentes (ETF) | Renta variable global | 7.7 % | 15.5 % | 0.18 | -10.2 % | 0.71 | 0.53 |
| Bonos del Tesoro 20+ años (ETF) | Bonos | -7.5 % | 14.2 % | -0.88 | -12.8 % | 0.07 | 0.11 |
| Cobre (futuro) | Metales | 3.0 % | 22.6 % | -0.09 | -23.1 % | 0.32 | 1.00 |
| Oro (futuro) | Metales | 27.4 % | 15.3 % | 1.47 | -8.2 % | 0.20 | 0.41 |
| Plata (futuro) | Metales | 21.9 % | 31.2 % | 0.55 | -16.9 % | 0.63 | 0.61 |
| Petróleo WTI (futuro) | Energía | 1.9 % | 28.8 % | -0.11 | -24.3 % | 0.05 | 0.25 |
| Gas natural (futuro) | Energía | 41.5 % | 78.9 % | 0.47 | -52.5 % | 0.12 | -0.03 |
| Maíz (futuro) | Agricultura | -1.1 % | 20.3 % | -0.30 | -22.4 % | -0.05 | 0.09 |
| Soya (futuro) | Agricultura | -21.6 % | 18.4 % | -1.45 | -26.1 % | -0.02 | 0.15 |
| Trigo (futuro) | Agricultura | -9.1 % | 26.8 % | -0.53 | -28.9 % | -0.06 | 0.06 |
| Café (futuro) | Agricultura | 68.2 % | 35.8 % | 1.78 | -19.7 % | 0.12 | 0.19 |
| Cacao (futuro) | Agricultura | 173.1 % | 71.0 % | 2.38 | -43.1 % | -0.15 | 0.03 |
| S&P 500 (ETF) | Índice | 25.6 % | 12.6 % | 1.65 | -8.4 % | 1.00 | 0.18 |

## Carteras

| Tramo | Cartera | Retorno | Volatilidad anual | Sharpe | Caída máxima |
|---|---|---|---|---|---|
| 2024 completo (dentro de muestra) | Pesos iguales | 29.8 % | 12.1 % | 2.06 | -9.1 % |
| 2024 completo (dentro de muestra) | Mínima varianza | 12.5 % | 7.3 % | 1.04 | -3.1 % |
| 2024 completo (dentro de muestra) | Máximo Sharpe | 71.1 % | 13.8 % | 4.80 | -7.9 % |
| 2024 completo (dentro de muestra) | S&P 500 (ETF) | 25.6 % | 12.6 % | 1.65 | -8.4 % |
| jul–dic 2024 (fuera de muestra) | Pesos iguales | 6.8 % | 12.9 % | 0.70 | -8.8 % |
| jul–dic 2024 (fuera de muestra) | Mínima varianza (est. ene–jun) | 4.1 % | 8.1 % | 0.42 | -4.1 % |
| jul–dic 2024 (fuera de muestra) | Máximo Sharpe (est. ene–jun) | 15.6 % | 16.5 % | 1.74 | -9.4 % |
| jul–dic 2024 (fuera de muestra) | S&P 500 (ETF) | 7.4 % | 14.3 % | 0.73 | -8.4 % |

Pesos de cada cartera en [`../datos/pesos_carteras.csv`](../datos/pesos_carteras.csv).

## Cómo leerlo y sus límites

- Las carteras «máximo Sharpe» y «mínima varianza» de la frontera usan los mismos datos con los que se evalúan: son resultados dentro de muestra y favorables por construcción. La prueba de julio a diciembre es la que dice cuánto se sostiene la idea.
- Un año es una muestra corta; 2024 estuvo dominado por pocas acciones (en especial Nvidia). Los pesos óptimos son muy sensibles a los retornos esperados.
- Los futuros se usan con el precio continuo que publica Yahoo; no incluyen costos de roll, comisiones ni deslizamiento.
