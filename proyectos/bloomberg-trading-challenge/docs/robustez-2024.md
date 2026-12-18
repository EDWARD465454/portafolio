# Robustez del análisis de mercado 2024

Backtest mensual con ventana móvil de 3 meses (abril–diciembre, tope 25 % por activo), intervalos de confianza por bootstrap de bloques (5 días, 4,000 réplicas) y sensibilidad al tope por activo.

## Backtest mensual (abril–diciembre 2024)

| Cartera | Retorno % | Volatilidad % | Sharpe | IC 95 % del Sharpe | Caída máx. % | Prob. de superar al S&P 500 |
|---|---|---|---|---|---|---|
| Pesos iguales | 15.9 | 12.9 | 1.27 | [-0.97; 3.37] | -9.1 | 59.0 % |
| Mínima varianza | 6.9 | 8.3 | 0.50 | [-1.47; 2.66] | -4.3 | 31.7 % |
| Máximo Sharpe | 9.7 | 14.9 | 0.54 | [-1.58; 2.76] | -9.8 | 37.0 % |
| S&P 500 (ETF) | 13.1 | 13.1 | 0.97 | [-1.38; 3.45] | -8.4 | — |

## Sensibilidad al tope por activo (pesos ene–jun, evaluación jul–dic)

S&P 500 en el mismo tramo: retorno 7.4 %, Sharpe 0.73.

| Tope | Cartera | Retorno % | Sharpe | Caída máx. % |
|---|---|---|---|---|
| 15 % | Mínima varianza | 5.3 | 0.70 | -4.8 |
| 15 % | Máximo Sharpe | 13.0 | 1.49 | -8.8 |
| 25 % | Mínima varianza | 4.1 | 0.42 | -4.1 |
| 25 % | Máximo Sharpe | 15.6 | 1.74 | -9.4 |
| 35 % | Mínima varianza | 4.1 | 0.42 | -4.1 |
| 35 % | Máximo Sharpe | 15.6 | 1.74 | -9.4 |
| 50 % | Mínima varianza | 4.1 | 0.42 | -4.1 |
| 50 % | Máximo Sharpe | 15.6 | 1.74 | -9.4 |
| 100 % | Mínima varianza | 4.1 | 0.42 | -4.1 |
| 100 % | Máximo Sharpe | 15.6 | 1.74 | -9.4 |
