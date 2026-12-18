# Bloomberg Global Trading Challenge · simulaciones de riesgo

> Participación en el **Bloomberg Global Trading Challenge** (Bloomberg for Education, 2024) con el equipo *The Stochastics Fantastics* de la Universidad Peruana de Ciencias Aplicadas (UPC): cinco estudiantes y un asesor docente.

![Portada](../../img/cover/blo.jpg)

## Estado del proyecto

| Parte | Estado |
|---|---|
| Participación, con certificado | Hecho |
| Resultados del equipo | No se publican aquí |
| Simulaciones didácticas (esta carpeta) | Hecho |

**Los gráficos son simulaciones con datos sintéticos y parámetros supuestos. No son resultados de la competencia.**

## Ideas de riesgo que ilustran

1. **Un precio, muchos futuros.** Se simulan 4 000 trayectorias de un activo a un año y se resumen con bandas de percentiles.

   ![Abanico](../../img/fig/bloomberg-1-abanico.png)

2. **¿Dónde termina?** Distribución del valor final: mediana de 108 (base 100), 5 % de los casos por debajo de 74, y 37 % de las trayectorias terminan perdiendo dinero, con los parámetros supuestos.

   ![Distribución](../../img/fig/bloomberg-2-distribucion.png)

3. **Mezclar para reducir riesgo.** 3 000 carteras al azar de cinco activos supuestos.

   ![Carteras](../../img/fig/bloomberg-3-carteras.png)

El método y los parámetros están en [`docs/metodo-simulacion.md`](docs/metodo-simulacion.md).

## Estructura

```
bloomberg-trading-challenge/
├── README.md
├── codigo/figuras.py
└── docs/metodo-simulacion.md
```

## Cómo reproducir

```bash
pip install numpy matplotlib pillow
python3 proyectos/bloomberg-trading-challenge/codigo/figuras.py
```

## Enlaces

- [Nota de Bloomberg sobre el Global Trading Challenge](https://www.bloomberg.com/company/press/8400-students-compete-in-bloomberg-global-trading-challenge-building-real-world-investing-skills)
- [Portafolio](https://edward465454.github.io/portafolio/)
