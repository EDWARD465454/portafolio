"""Estilo común de las figuras del portafolio (matplotlib)."""
import os, re, textwrap
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.lines import Line2D

# Paleta de informe: azul acero, azul noche, rojo apagado y grises; sin verdes.
INK, COBRE, VERDE, AZUL = "#1b1f27", "#b5302a", "#4a8bad", "#1f4e79"
ARENA, GRIS, PAPEL, ORO = "#c3ccd6", "#4d5563", "#ffffff", "#8aa4bd"
LINEA = "#e3e3e3"
TITULO, SUBTIT = "#2e6a94", "#5f8db0"   # encabezado de la figura, como en los informes del FMI
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def aplicar():
    mpl.rcParams.update({
        "figure.facecolor": "white", "axes.facecolor": "white",
        "axes.edgecolor": "#262a31", "axes.linewidth": .8,
        "axes.grid": True, "axes.grid.axis": "both", "grid.color": "#e3e3e3", "grid.linewidth": .6,
        "axes.axisbelow": True,
        "axes.spines.top": True, "axes.spines.right": True, "axes.spines.left": True,
        "axes.titlesize": 10.5, "axes.titleweight": "bold",
        "axes.titlelocation": "left", "axes.titlepad": 9,
        "axes.labelcolor": INK, "axes.labelsize": 9.5,
        "xtick.color": "#262a31", "ytick.color": "#262a31", "xtick.labelcolor": INK, "ytick.labelcolor": INK,
        "xtick.direction": "out", "ytick.direction": "out",
        "xtick.major.size": 3.5, "ytick.major.size": 3.5, "xtick.labelsize": 9.5, "ytick.labelsize": 9.5,
        "font.family": "Inter", "font.size": 10, "text.color": INK,
        "legend.frameon": False, "legend.fontsize": 9.5,
        "figure.dpi": 100, "savefig.dpi": 300,
        "svg.fonttype": "path", "svg.hashsalt": "portafolio",
    })


# ---- Marco editorial: titular que enuncia la conclusión, subtítulo con la unidad, fuente y nota al pie ----
def _ajustar_rejilla(fig):
    for a in fig.axes:
        if a.get_label() == "<colorbar>" or a.images or not a.axison:
            continue
        etiquetas = [t.get_text() for t in a.get_yticklabels()]
        categorico = any(re.search(r"[A-Za-zÁÉÍÓÚáéíóúñ]", e) for e in etiquetas)
        if categorico:
            a.grid(False); a.grid(axis="x", visible=True)
        for c in a.collections:
            try:
                if len(c.get_offsets()) > 400: c.set_rasterized(True)
            except Exception:
                pass


def _lineas(texto, ancho_pulg, pt, factor=.52):
    n = max(20, int(ancho_pulg * 72 / (pt * factor)))
    return textwrap.wrap(texto, n) or [""]


def _marco(fig, titulo, sub, nota, movil):
    """Agrega el encabezado y el pie; devuelve una función que lo deshace."""
    W, H0 = fig.get_size_inches()
    tp, sp, np_ = (12.5, 8.8, 7.6) if movil else (15.5, 10.2, 8.4)
    lt, ls, ln = tp * 1.28 / 72, sp * 1.42 / 72, np_ * 1.45 / 72
    ancho = W - .3
    tl = _lineas(titulo, ancho, tp, .56) if titulo else []
    sl = _lineas(sub, ancho, sp) if sub else []
    nl = []
    if nota:
        for par in nota.split("\n"):
            nl += _lineas(par, ancho, np_, .5)
    hh = (.30 + len(tl) * lt + (.07 + len(sl) * ls if sl else 0) + .16) if tl else .06
    fb = (.16 + len(nl) * ln + .14) if nl else .1
    H1 = H0 + hh + fb
    guardado = [(a, a.get_position().frozen()) for a in fig.axes]
    textos = [(t, t.get_position()) for t in fig.texts]
    for a, p in guardado:
        a.set_position([p.x0, (p.y0 * H0 + fb) / H1, p.width, p.height * H0 / H1])
    for t, (x, y) in textos:
        t.set_y((y * H0 + fb) / H1)
    fig.set_size_inches(W, H1)
    art = []
    x0 = .14 / W
    yy = H1 - .10
    if tl:
        yy = H1 - .22
        for l in tl:
            art.append(fig.text(x0, yy / H1, l, fontsize=tp, fontweight="bold", va="top", ha="left", color=TITULO)); yy -= lt
        yy -= .07
        for l in sl:
            art.append(fig.text(x0, yy / H1, "(" + l + ")" if len(sl) == 1 else l, fontsize=sp, va="top", ha="left", color=SUBTIT)); yy -= ls
    if nl:
        yy = fb - .08
        for l in nl:
            art.append(fig.text(x0, yy / H1, l, fontsize=np_, va="top", ha="left", color=INK)); yy -= ln

    def deshacer():
        for z in art: z.remove()
        fig.set_size_inches(W, H0)
        for a, p in guardado: a.set_position(p)
        for t, (x, y) in textos: t.set_y(y)
    return deshacer


def _salvar(fig, ruta):
    fig.savefig(ruta, facecolor="white", format="svg", metadata={"Date": None, "Creator": "matplotlib"})


def guardar(fig, nombre, nota=None):
    """Guarda img/fig/<nombre>.svg (y <nombre>-m.svg para celular) con titular, subtítulo, fuente y nota."""
    from titulares import TITULARES
    t = TITULARES.get(nombre, (None, None))
    titulo, sub = t[0], t[1]
    if len(t) > 2: nota = t[2]
    axs = [a for a in fig.axes if a.get_visible() and a.get_label() != "<colorbar>"]
    diagrama = bool(axs) and all(not x.axison for x in axs)
    sup = getattr(fig, "_suptitle", None)
    if sup is not None:
        titulo = titulo or sup.get_text(); sup.remove(); fig._suptitle = None
    if len(axs) == 1 and not diagrama:
        titulo = titulo or axs[0].get_title(); axs[0].set_title("")
    if not diagrama:
        _ajustar_rejilla(fig)
    ruta = os.path.join(RAIZ, "img", "fig", nombre + ".svg")
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    if nota and not nota.startswith(("Fuente", "Nota")) and "Fuente:" not in nota:
        nota = "Nota: " + nota
    W0, H0 = fig.get_size_inches()
    if W0 > 9.6 and not diagrama:   # lienzo de 9.6 pulgadas: el texto se lee mejor al ajustarse a la página
        fig.set_size_inches(9.6, H0 * .92)
        try: fig.tight_layout(rect=(0, .03, 1, 1))
        except Exception: pass
    deshacer = _marco(fig, titulo, sub, nota, False)
    _salvar(fig, ruta)
    deshacer()
    sub_m = sub.replace("Izquierda", "Arriba").replace("Derecha", "Abajo") if (sub and len(axs) == 2) else sub
    if diagrama and len(axs) == 2:     # mapas de dos paneles: se apilan en el celular
        fig.set_size_inches(6.0, 8.4)
        axs[0].set_position([.06, .56, .88, .34]); axs[1].set_position([.06, .08, .88, .40])
        _marco(fig, titulo, sub_m, nota, True); _salvar(fig, ruta[:-4] + "-m.svg"); plt.close(fig); print("guardado", ruta); return
    if diagrama:
        _marco(fig, titulo, sub, nota, False); _salvar(fig, ruta[:-4] + "-m.svg"); plt.close(fig); print("guardado", ruta); return
    # Versión para celular (-m): lienzo angosto; dos paneles se apilan.
    w, h = fig.get_size_inches()
    if len(axs) == 2:
        fig.set_size_inches(6.0, 9.0)
        axs[0].set_position([.17, .57, .70, .34]); axs[1].set_position([.17, .10, .70, .34])
    else:
        fig.set_size_inches(6.0, max(h, 4.6))
        try: fig.tight_layout(rect=(0, .03, 1, 1))
        except Exception: pass
    try:
        fig.canvas.draw(); ancho = fig.bbox.width
        for a in fig.axes:
            for t in a.texts:
                if t.get_window_extent().x1 > ancho and len(t.get_text()) > 30:
                    t.set_text(textwrap.fill(t.get_text().replace("\n", " "), 34))
            if len(a.texts) > 100:
                for t in a.texts: t.set_fontsize(5.6)
        for a in axs:
            for tt in (a.title, a._left_title, a._right_title):
                if tt.get_text() and (tt.get_window_extent().x1 > ancho - 4):
                    tt.set_text(textwrap.fill(tt.get_text(), 40))
        fig.canvas.draw()
        for a in axs:
            bb = a.get_tightbbox(); d = 6 - bb.x0
            if d > 0:
                p = a.get_position(); a.set_position([p.x0 + d / ancho, p.y0, max(.2, p.width - d / ancho), p.height])
    except Exception as e:
        print("ajuste móvil:", e)
    _marco(fig, titulo, sub_m, nota, True)
    _salvar(fig, ruta[:-4] + "-m.svg")
    plt.close(fig)
    print("guardado", ruta, os.path.getsize(ruta) // 1024, "KB")
