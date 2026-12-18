# Robustez del análisis de mercado 2024

Backtest mensual con ventana móvil de 3 meses (abril–diciembre, tope 40 % por activo), intervalos de confianza por bootstrap de bloques (5 días, 4,000 réplicas) y sensibilidad al tope por activo.

## Backtest mensual (abril–diciembre 2024)

| Cartera | Retorno % | Volatilidad % | Sharpe | IC 95 % del Sharpe | Caída máx. % | Prob. de superar al S&P 500 |
|---|---|---|---|---|---|---|
| Pesos iguales | 9.0 | 16.5 | 0.43 | [-1.81; 2.75] | -11.5 | 29.8 % |
| Mínima varianza | 13.4 | 11.3 | 1.16 | [-1.15; 3.58] | -7.1 | 55.8 % |
| Máximo Sharpe | 13.0 | 15.1 | 0.83 | [-1.44; 3.27] | -11.4 | 44.3 % |
| S&P 500 (ETF) | 13.1 | 13.1 | 0.97 | [-1.38; 3.45] | -8.4 | — |

## Sensibilidad al tope por activo (pesos ene–jun, evaluación jul–dic)

S&P 500 en el mismo tramo: retorno 7.4 %, Sharpe 0.73.

| Tope | Cartera | Retorno % | Sharpe | Caída máx. % |
|---|---|---|---|---|
| 20 % | Mínima varianza | 4.7 | 0.39 | -7.4 |
| 20 % | Máximo Sharpe | 9.0 | 0.83 | -8.4 |
| 30 % | Mínima varianza | 6.9 | 0.78 | -6.7 |
| 30 % | Máximo Sharpe | 10.0 | 0.98 | -8.4 |
| 40 % | Mínima varianza | 7.5 | 0.89 | -6.5 |
| 40 % | Máximo Sharpe | 10.0 | 0.98 | -8.4 |
| 50 % | Mínima varianza | 7.5 | 0.89 | -6.5 |
| 50 % | Máximo Sharpe | 10.0 | 0.98 | -8.4 |
| 100 % | Mínima varianza | 7.5 | 0.89 | -6.5 |
| 100 % | Máximo Sharpe | 10.0 | 0.98 | -8.4 |
