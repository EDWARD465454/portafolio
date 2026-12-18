# Bloomberg Global Trading Challenge · simulaciones de riesgo

> Participación en el **Bloomberg Global Trading Challenge** (Bloomberg for Education, 2024) con el equipo *The Stochastics Fantastics* de la Universidad Peruana de Ciencias Aplicadas (UPC): cinco estudiantes y un asesor docente.

![Portada](../../img/cover/blo.jpg)

## Estado del proyecto

| Parte | Estado |
|---|---|
| Participación, con certificado | Hecho |
| Análisis de acciones y commodities con datos reales de 2024 (carpeta `datos/`, `codigo/`) | Hecho |
| Posiciones y resultados del equipo en la competencia | No se publican aquí |
| Simulaciones didácticas (`codigo/figuras.py`) | Hecho; no están en la página |

**El análisis usa precios reales de 2024 (Yahoo Finance, precios ajustados). No son posiciones ni resultados de la competencia.**

## Análisis de mercado 2024

Veinte activos de siete clases (acciones, mineras de cobre, ETF de Perú y emergentes, bonos del Tesoro, metales, energía y agricultura) y el S&P 500 de referencia. Resultados completos en [`docs/analisis-mercado-2024.md`](docs/analisis-mercado-2024.md).

1. ![Riesgo y retorno](../../img/fig/bloomberg-4-riesgo-retorno.png)
2. ![Correlaciones](../../img/fig/bloomberg-5-correlaciones.png)
3. ![Frontera eficiente](../../img/fig/bloomberg-6-frontera.png)
4. **Prueba fuera de muestra:** pesos estimados con enero–junio y evaluados de julio a diciembre: máximo Sharpe +15.6 %, S&P 500 +7.4 %, pesos iguales +6.8 %, mínima varianza +4.1 %. Las cifras dentro de muestra son favorables por construcción.

   ![Fuera de muestra](../../img/fig/bloomberg-7-fuera-de-muestra.png)

Consultas SQL sobre la base `datos/trading.sqlite`: [`docs/consultas.sql`](docs/consultas.sql) y sus resultados en [`docs/resultados-consultas.md`](docs/resultados-consultas.md).

## Estructura

```
bloomberg-trading-challenge/
├── README.md
├── codigo/  bajar_datos.py · analisis.py · crear_base.py · figuras.py (simulaciones)
├── datos/   precios_2024.csv · resumen · carteras · pesos · trading.sqlite
└── docs/    analisis-mercado-2024.md · consultas.sql · resultados-consultas.md · metodo-simulacion.md
```

## Cómo reproducir

```bash
pip install numpy pandas scipy matplotlib pillow requests
python3 proyectos/bloomberg-trading-challenge/codigo/bajar_datos.py
python3 proyectos/bloomberg-trading-challenge/codigo/analisis.py
python3 proyectos/bloomberg-trading-challenge/codigo/crear_base.py
```

## Enlaces

- [Nota de Bloomberg sobre el Global Trading Challenge](https://www.bloomberg.com/company/press/8400-students-compete-in-bloomberg-global-trading-challenge-building-real-world-investing-skills)
- [Portafolio](https://edward465454.github.io/portafolio/)

## Robustez

Backtest mensual con ventana móvil, bootstrap de bloques para el Sharpe y sensibilidad al tope por activo: [`docs/robustez-2024.md`](docs/robustez-2024.md), `codigo/robustez.py`.
