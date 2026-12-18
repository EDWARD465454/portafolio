# Mentoría a becarios de PRONABEC · Talentos en Acción

> Voluntariado como **Talento Guía Académico** en *Talentos en Acción*, el programa de PRONABEC donde becarios se acompañan entre sí.

![Portada](../../img/cover/men.jpg)

## Estado del proyecto

| Parte | Estado |
|---|---|
| Voluntariado realizado | Hecho (constancia emitida) |
| Cifras de esta carpeta | Tomadas de la constancia |
| Evidencias de las reuniones mensuales | No publicadas |

## Mi rol

Según la constancia, el rol tenía tres acciones: identificar las necesidades de los becarios, planificar actividades de mentoría con reuniones mensuales reportadas con evidencias, y reportar a tiempo las situaciones que requerían atención.

![Rol](../../img/fig/pronabec-3-rol.png)

## Las cifras

- **70 sesiones** de mentoría.
- **3 horas** por sesión, en promedio.
- **210 horas** en total.
- **Temas:** economía y econometría.

![Sesiones](../../img/fig/pronabec-1-sesiones.png)

![Horas acumuladas](../../img/fig/pronabec-2-horas.png)

La curva de horas usa el promedio de 3 horas por sesión; no es el registro sesión por sesión.

## Estructura

```
mentoria-pronabec/
├── README.md
└── codigo/figuras.py
```

## Cómo reproducir

```bash
pip install numpy matplotlib pillow
python3 proyectos/mentoria-pronabec/codigo/figuras.py
```

## Enlaces

- [Talentos en Acción, el voluntariado de PRONABEC](https://www.gob.pe/institucion/pronabec/noticias/987970-talentos-en-accion-descubre-el-voluntariado-del-pronabec-que-promueve-el-apoyo-entre-becarios-para-su-exito-academico-y-profesional)
- [PRONABEC en gob.pe](https://www.gob.pe/institucion/pronabec/)
- [Portafolio](https://edward465454.github.io/portafolio/)

## Contexto

Matrícula bruta en educación superior de Perú y Colombia (Banco Mundial): `datos/matricula_superior_bm.csv`, `codigo/contexto.py`, figura `img/fig/pronabec-4-matricula.png`.

## Evidencia publicada

- `codigo/evidencia.py` grafica la deserción de becarios que reporta PRONABEC (38 % en 2012, 26 % en 2015, 9 % en 2018, 0.1 % en 2024; nota de Andina, 2024). Datos en `datos/desercion_pronabec.csv`.
- Bettinger y Baker (NBER w16881): estudio aleatorizado de acompañamiento estudiantil en ocho universidades (más de 13,500 estudiantes).
- Mapas: `proyectos/comun/mapas.py` (límites INEI/IGN simplificados).

Dato aportado por el mentor: promedio del grupo (≈10 becarios) de 11 a 16 en escala 0–20 (`datos/promedio_grupo.csv`). Pendiente: asistencia, gestiones resueltas y notas por becario.
