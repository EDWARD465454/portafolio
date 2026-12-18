"""Estilo común de las figuras del portafolio (matplotlib)."""
import os
import matplotlib as mpl
import matplotlib.pyplot as plt
from PIL import Image

INK, COBRE, VERDE, AZUL = "#101b30", "#b4572b", "#5b6f8f", "#22365a"
ARENA, GRIS, PAPEL, ORO = "#b9c0cc", "#5b6578", "#f7f3ec", "#8b97ac"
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
    diagrama = bool(axs) and all(not x.axison for x in axs)
    if diagrama:        # diagramas sin ejes: la versión móvil es la misma imagen
        fig.savefig(ruta[:-4] + '-m.png', facecolor='white'); plt.close(fig); print('guardado', ruta); return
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
        fig.canvas.draw(); ancho = fig.bbox.width; alto = fig.bbox.height; envuelto = False
        # textos dentro de los ejes que se salen: se parten en líneas
        for a in fig.axes:
            for t in a.texts:
                if t.get_window_extent().x1 > ancho and '\n' not in t.get_text() and len(t.get_text()) > 30:
                    t.set_text(textwrap.fill(t.get_text(), 34))
                elif t.get_window_extent().x1 > ancho:
                    t.set_text(textwrap.fill(t.get_text().replace('\n', ' '), 34))
        # mapas con muchas casillas: números más chicos
        for a in fig.axes:
            if len(a.texts) > 100:
                for t in a.texts: t.set_fontsize(5.6)
        # títulos que se cortan: se parten en dos líneas
        for a in axs:
            for tt in (a.title, a._left_title, a._right_title):
                if tt.get_text():
                    bb = tt.get_window_extent()
                    if bb.x1 > ancho - 4 or bb.x0 < 4:
                        tt.set_text(textwrap.fill(tt.get_text(), 40)); tt.set_ha('left'); tt.set_x(0)
                        envuelto = True
        if envuelto and len(axs) != 2:
            fig.tight_layout(rect=(0, .07, 1, 1))
        fig.canvas.draw()
        # etiquetas de ejes que se salen por la izquierda: se mueve el panel hacia adentro
        for a in axs:
            bb = a.get_tightbbox(); d = 6 - bb.x0
            if d > 0:
                p = a.get_position(); a.set_position([p.x0 + d / ancho, p.y0, max(.2, p.width - d / ancho), p.height])
        fig.canvas.draw()
        # pie de nota que choca con el eje x: se sube el panel inferior
        pie = [t for t in fig.texts if nota and t.get_text().startswith(textwrap.fill(nota, 78)[:20])]
        if pie:
            y1 = pie[0].get_window_extent().y1
            bajo = min(axs, key=lambda a: a.get_position().y0)
            d = y1 + 8 - bajo.get_tightbbox().y0
            if d > 0:
                p = bajo.get_position(); bajo.set_position([p.x0, p.y0 + d / alto, p.width, max(.12, p.height - d / alto)])
    except Exception as e:
        print('ajuste de texto móvil:', e)
    try:
        fig.savefig(ruta[:-4] + "-m.png", facecolor="white")
        Image.open(ruta[:-4] + "-m.png").convert("RGB").save(ruta[:-4] + "-m.png", optimize=True)
    except Exception as e:
        print("sin versión móvil:", e)
    plt.close(fig)
    print("guardado", ruta, os.path.getsize(ruta) // 1024, "KB")
