# Metodología y fuentes

## Criterios

1. **Cada cifra lleva su fuente** en el CSV correspondiente (`datos/*.csv`, columna `fuente`).
2. Para producción se usan las cifras de **cobre contenido en concentrado** que publica MMG en sus informes de producción y anuales. No se mezclan con otras series.
3. Si una fuente no da una cifra, queda vacía y el gráfico muestra «s/d». No se interpola ni se estima.
4. Las cifras de 2026 llegan hasta septiembre (informe de producción del tercer trimestre) y la «guía» es la que anuncia MMG, no un resultado.

## Notas de lectura

- Las series del Ministerio y de la prensa pueden diferir levemente de las de MMG. Por ejemplo, la nota de Andina del 10 de enero de 2022 recoge 385,308 t para 2018 y MMG informa 385,299 t. Aquí se usa MMG.
- El costo C1 es el costo directo en efectivo por libra de cobre, según lo define MMG. Los años sin cifra en los informes revisados no se grafican.
- Las cifras de empleo y comunidad (2019) vienen del Informe de Sostenibilidad de Las Bambas 2019; hay que buscar el informe más reciente para actualizarlas.
- Las reservas (6.882 Mt de cobre) están al 30 de junio de 2018 sobre una base del 100 %.
- Una presentación de resultados de MMG da 225 kt para 2022 en un cuadro, mientras que el informe de producción del cuarto trimestre de 2022 da 254,836 t. Se usa el informe de producción.

## Fuentes

La lista completa, con enlace y marca de revisión, está en [`datos/fuentes.csv`](../datos/fuentes.csv). Los documentos de MMG se revisaron abriéndolos; los titulares de prensa marcados `no` se tomaron de resultados de búsqueda y están pendientes de lectura.

## Actualizar

1. Agregar la nueva cifra al CSV con su fuente.
2. Ejecutar `codigo/exportar_datos.py` (sitio) y `codigo/figuras.py` (gráficos).
