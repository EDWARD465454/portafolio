# Método de las simulaciones

Todo es sintético: sirve para explicar ideas, no para describir el desempeño del equipo.

## 1. Trayectorias de un activo (movimiento browniano geométrico)

`S(t+dt) = S(t) · exp((μ − σ²/2)·dt + σ·√dt·Z)`, con `Z ~ N(0, 1)`.

| Parámetro | Valor supuesto |
|---|---|
| Retorno esperado anual μ | 9 % |
| Volatilidad anual σ | 22 % |
| Pasos | 252 (días de mercado) |
| Trayectorias | 4 000 |
| Semilla | 2024 |

## 2. Distribución del valor final

Se toma el valor en el paso 252 de cada trayectoria (base 100) y se resume con mediana, percentil 5 y proporción de trayectorias por debajo de 100.

## 3. Carteras al azar

Cinco activos con retornos y volatilidades **supuestos**:

| Activo | Retorno | Volatilidad |
|---|---|---|
| Bonos | 6 % | 12 % |
| Índice | 9 % | 20 % |
| Sector A | 11 % | 26 % |
| Sector B | 14 % | 34 % |
| Caja | 5 % | 8 % |

Correlaciones supuestas entre bonos, índice y sectores (de 0.2 a 0.7); la caja no está correlacionada. Los pesos se sortean con una distribución de Dirichlet (3 000 carteras). El riesgo de cada cartera es `√(wᵀ Σ w)` y el color muestra el retorno por unidad de riesgo.

## Límites

No modela costos, saltos de precio, colas pesadas ni cambios de volatilidad. Es una herramienta pedagógica.
