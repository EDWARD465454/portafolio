# Código de los gráficos del portafolio

Cada script genera las figuras de una tarjeta de proyecto y las guarda en `img/fig/`.

| Script | Tarjeta | Datos |
|---|---|---|
| `willakuy.py` | Willakuy (Data2AIChallenge) | **Sintéticos** de ejemplo, semilla 2026. Se reemplazan cuando esté lista la base real. |
| `cies.py` | CIES, Perú vs Colombia | **Reales**: Banco Mundial (`datos/bm.csv`, descargado con `bajar_bm.py`). |
| `grau.py` | Puente Salud Grau | Diseño del piloto: metas, no resultados. |
| `pronabec.py` | Mentoría PRONABEC | Cifras de mi constancia (70 sesiones, 3 h, 210 h). |
| `bloomberg.py` | Bloomberg Global Trading Challenge | **Sintéticos** (simulación didáctica, semilla 2024). |

## Uso

```bash
pip install numpy matplotlib pillow
python3 codigo/willakuy.py     # o cualquiera de los otros
```

`estilo.py` define los colores y el estilo común. Cada figura lleva al pie una nota que dice de dónde salen sus datos.
