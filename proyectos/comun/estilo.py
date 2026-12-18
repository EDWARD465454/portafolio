"""Estilo común de las figuras del portafolio (matplotlib)."""
import os
import matplotlib as mpl
import matplotlib.pyplot as plt
from PIL import Image

INK, COBRE, VERDE, AZUL = "#101b30", "#b4572b", "#2e5d47", "#22365a"
ARENA, GRIS, PAPEL, ORO = "#b9a98a", "#5b6578", "#f7f3ec", "#c28a2c"
LINEA = "#e6e1d3"
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def aplicar():
    mpl.rcParams.update({
        "figure.facecolor": "white", "axes.facecolor": "white",
        "axes.edgecolor": "#c9c2b0", "axes.linewidth": .8,
        "axes.grid": True, "grid.color": LINEA, "grid.linewidth": .8,
        "axes.spines.top": False, "axes.spines.right": False,
        "axes.titlesize": 12.5, "axes.titleweight": "bold",
        "axes.titlelocation": "left", "axes.titlepad": 12,
        "axes.labelcolor": GRIS, "axes.labelsize": 10,
        "xtick.color": GRIS, "ytick.color": GRIS,
        "font.size": 10.5, "text.color": INK,
        "legend.frameon": False, "legend.fontsize": 9.5,
        "figure.dpi": 100, "savefig.dpi": 240,
    })


def guardar(fig, nombre, nota=None):
    """Guarda en img/fig/<nombre>.png con una nota al pie (fuente o aviso de datos)."""
    if nota:
        fig.text(.012, .012, nota, fontsize=8.2, color=GRIS, ha="left", va="bottom")
    ruta = os.path.join(RAIZ, "img", "fig", nombre + ".png")
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    fig.savefig(ruta, facecolor="white")
    plt.close(fig)
    Image.open(ruta).convert("RGB").save(ruta, optimize=True)  # color completo, sin cuantizar
    print("guardado", ruta, os.path.getsize(ruta) // 1024, "KB")
