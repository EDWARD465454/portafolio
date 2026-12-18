# Robustez de la línea de base «solo calendario»

Para cada año se predice qué semanas tendrán al menos una detección con lo ocurrido en los otros 12 años. Intervalo: bootstrap por años (500 réplicas). Mejora de Brier: reducción del error frente a la frecuencia media.

| Distrito | Suavizado (semanas) | Semanas con foco | AUC | IC 95 % | Mejora Brier |
|---|---|---|---|---|---|
| Curahuasi | 1 | 28 % | 0.81 | [0.79; 0.84] | 25 % |
| Curahuasi | 3 | 28 % | 0.82 | [0.80; 0.85] | 27 % |
| Curahuasi | 5 | 28 % | 0.82 | [0.80; 0.85] | 27 % |
| Huanipaca | 1 | 25 % | 0.79 | [0.77; 0.81] | 18 % |
| Huanipaca | 3 | 25 % | 0.80 | [0.78; 0.83] | 21 % |
| Huanipaca | 5 | 25 % | 0.80 | [0.78; 0.82] | 21 % |
