# Diseño de la base de datos de Willakuy

Documento de **diseño**. Describe la base que se está armando; no contiene datos ni resultados. Las fuentes concretas están por confirmar.

## Unidad de análisis

Un registro por **distrito × semana** (primero Curahuasi, ubigeo 03100; luego, de ser posible, distritos vecinos).

## Variable a estimar

`riesgo_semanal` con tres niveles: `bajo`, `medio`, `alto`. El criterio para definirlos se fijará con la base real y con el historial de quemas e incendios disponible.

## Variables previstas

| Variable | Tipo | Para qué |
|---|---|---|
| Lluvia acumulada de 30 días | clima | Sequedad del terreno |
| Humedad del aire | clima | Facilidad de propagación |
| Temperatura máxima | clima | Condiciones de la semana |
| Focos de calor previos | satelital | Historial reciente de fuego |
| Cobertura vegetal | satelital | Material combustible |
| Historial de quemas agrícolas | registros | Calendario de quemas de la zona |

## Fuentes candidatas (por confirmar)

Servicio meteorológico nacional (clima), detección satelital de focos de calor y productos de vegetación de acceso abierto. Se elegirá según disponibilidad, resolución y licencia, y se registrará aquí cada fuente con su enlace y fecha de descarga.

## Pasos de armado

1. Definir la unidad y el calendario semanal.
2. Descargar y documentar cada fuente.
3. Limpiar y unir por distrito y semana.
4. Revisar valores faltantes y calidad.
5. Entregar la base al modelo.

## Mensaje semanal

Estructura prevista: nivel de riesgo (semáforo) + una frase + una recomendación. La versión en quechua se incorporará cuando esté revisada.
