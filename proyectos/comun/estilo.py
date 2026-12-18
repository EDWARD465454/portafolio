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
    Image.open(ruta).convert("RGB").save(ruta, optimize=True)  # color completo, sin cuantizar
    # Versión para celular (-m): lienzo angosto, de modo que el texto se vea más grande al ajustarse al ancho.
    import textwrap
    w, h = fig.get_size_inches()
    axs = [a for a in fig.axes if a.get_visible() and a.get_label() != '<colorbar>']
    if len(axs) == 2:   # dos paneles: se apilan uno sobre otro
        fig.set_size_inches(6.0, 9.2)
        axs[0].set_position([.17, .57, .68, .34]); axs[1].set_position([.17, .10, .68, .34])
    else:
        fig.set_size_inches(6.0, max(h, 4.6) * 1.02)
        try:
            fig.tight_layout(rect=(0, .07, 1, 1))
        except Exception:
            pass
    for t in fig.texts:
        if nota and t.get_text() == nota:
            t.set_text(textwrap.fill(nota, 78)); t.set_fontsize(7.6)
    try:
        fig.canvas.draw(); ancho = fig.bbox.width
        for a in fig.axes:
            for t in a.texts:
                if t.get_window_extent().x1 > ancho and '\n' not in t.get_text() and len(t.get_text()) > 30:
                    t.set_text(textwrap.fill(t.get_text(), 34))
                elif t.get_window_extent().x1 > ancho:
                    t.set_text(textwrap.fill(t.get_text().replace('\n', ' '), 34))
    except Exception as e:
        print('ajuste de texto móvil:', e)
    try:
        fig.savefig(ruta[:-4] + "-m.png", facecolor="white")
        Image.open(ruta[:-4] + "-m.png").convert("RGB").save(ruta[:-4] + "-m.png", optimize=True)
    except Exception as e:
        print("sin versión móvil:", e)
    plt.close(fig)
    print("guardado", ruta, os.path.getsize(ruta) // 1024, "KB")
