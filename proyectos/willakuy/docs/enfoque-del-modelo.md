# Enfoque previsto para el modelo de riesgo

Documento de **diseño**: describe cómo se probará el modelo cuando la base esté lista. No hay resultados todavía.

## Qué se quiere predecir

El nivel de riesgo de incendio por quemas agrícolas de la semana siguiente en un distrito: `bajo`, `medio` o `alto`.

## Cómo se evaluará (antes de mostrar un resultado)

1. **Validación en el tiempo.** Entrenar con temporadas anteriores y probar con una temporada posterior; no mezclar semanas al azar, porque eso inflaría el acierto.
2. **Línea de comparación.** Medir el modelo contra una regla simple (por ejemplo, «riesgo alto en los meses secos») para saber si aporta algo más que el calendario.
3. **Métricas.** Curva ROC y AUC, y sobre todo aciertos y falsas alarmas por nivel, porque una falsa alarma constante hace que las familias dejen de creer en el aviso.
4. **Calibración.** Verificar que «riesgo alto» signifique lo mismo en distintas temporadas.
5. **Importancia de variables.** Explicar qué variables mueven la alerta, para poder contárselo a las familias y a las autoridades.

Aún no hay resultados del modelo; esta carpeta documenta el diseño y el avance de la base.

## Del número al aviso

| Decisión | Criterio |
|---|---|
| Umbrales del semáforo | Equilibrar falsas alarmas y alertas perdidas con ayuda de los actores locales |
| Texto del mensaje | Corto, claro y con una recomendación concreta |
| Idioma | Castellano y quechua; el quechua se incluirá cuando esté revisado |
| Canales | SMS, WhatsApp y radio |

## Límites a declarar

El modelo estima riesgo, no predice incendios individuales. Depende de la calidad y de la cobertura de las fuentes abiertas, y su desempeño debe revisarse cada temporada.
