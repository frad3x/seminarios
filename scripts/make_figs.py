"""Figuras originais do relatório ADAPTIS (cores do template SEM/DEM-UA).
Uso: python3 -I make_figs.py <pasta_figs>"""
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle, FancyArrowPatch
from PIL import Image
import numpy as np

OUT = sys.argv[1]
FD = "/usr/share/texlive/texmf-dist/fonts/opentype/google/roboto/"
for f in ("Roboto-Regular.otf", "Roboto-Bold.otf", "Roboto-Italic.otf"):
    font_manager.fontManager.addfont(FD + f)
plt.rcParams.update({"font.family": ["Roboto", "DejaVu Sans"], "font.size": 9, "axes.unicode_minus": False})

GREEN = "#6BA61E"
GREEN_L = "#A9CF6F"
GREEN_XL = "#E3F0D0"
DARK = "#222222"
MUTED = "#595959"
GREY = "#BDBDBD"
LGREY = "#EBEBEB"
BG = "#F7F7F7"
CM = 1 / 2.54


def canvas(w, h):
    fig = plt.figure(figsize=(w * CM, h * CM), dpi=300)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, w)
    ax.set_ylim(0, h)
    ax.axis("off")
    return fig, ax


def box(ax, x, y, w, h, fc=BG, ec="none", r=0.25, lw=0.8):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}",
                                fc=fc, ec=ec, lw=lw))


def arrow(ax, p0, p1, color=GREEN, lw=1.6, ms=10, style="-|>", ls="-"):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle=style, mutation_scale=ms, color=color,
                                 lw=lw, linestyle=ls, shrinkA=0, shrinkB=0))


def put_img(ax, path, x, y, h, w=None):
    im = Image.open(os.path.join(OUT, path))
    bb = im.getbbox()
    im = im.crop(bb)
    ar = im.width / im.height
    if w is None:
        w = h * ar
    elif w / h > ar:
        x += (w - h * ar) / 2
        w = h * ar
    else:
        y += (h - w / ar) / 2
        h = w / ar
    ax.imshow(np.asarray(im), extent=(x, x + w, y, y + h), zorder=3, interpolation="lanczos")
    return w


def save(fig, name):
    fig.savefig(os.path.join(OUT, name), dpi=300, facecolor="white")
    plt.close(fig)


# --------------------------------------------------------------- graphical abstract
def graphical_abstract():
    W, H = 24, 12.5
    fig, ax = canvas(W, H)
    ax.text(0.3, 12.0, "ADAPTIS", fontsize=17, fontweight="bold", color=DARK, va="center")
    ax.text(3.3, 12.0, "Prótese modular de membro inferior que se ajusta a cada pessoa",
            fontsize=10.5, color=MUTED, va="center")
    ax.plot([0.3, W - 0.3], [11.5, 11.5], color=GREEN, lw=1.4)

    # coluna 1: problema
    box(ax, 0.3, 0.4, 6.0, 10.7)
    ax.text(0.65, 10.55, "PROBLEMA", fontsize=9, fontweight="bold", color=GREEN, va="center")
    ax.text(0.65, 9.75, "Mais pessoas com amputação,\npouco acesso e ajustes lentos",
            fontsize=9.5, fontweight="bold", color=DARK, va="center", linespacing=1.2)
    # barras 1,6 -> 3,6
    base = 5.2
    for x, v, lab, c in [(1.0, 1.6, "2005", GREY), (2.6, 3.6, "2050", GREEN)]:
        ax.add_patch(Rectangle((x, base), 1.2, v * 0.85, fc=c, ec="none"))
        ax.text(x + 0.6, base + v * 0.85 + 0.3, f"{v:.1f} M".replace(".", ","), fontsize=10,
                fontweight="bold", color=DARK, ha="center", va="center")
        ax.text(x + 0.6, base - 0.32, lab, fontsize=8, color=MUTED, ha="center", va="center")
    ax.plot([0.8, 4.0], [base, base], color=DARK, lw=0.7)
    ax.text(4.3, 6.6, "pessoas com\nperda de\nmembro\n(EUA)", fontsize=7.5, color=MUTED, va="center",
            linespacing=1.15)
    # pictograma 1 em 10
    for k in range(10):
        r, c = divmod(k, 5)
        px, py = 0.95 + c * 0.62, 3.55 - r * 0.85
        col = GREEN if k == 0 else GREY
        ax.add_patch(Circle((px, py + 0.33), 0.13, fc=col, ec="none"))
        ax.add_patch(FancyBboxPatch((px - 0.16, py - 0.17), 0.32, 0.38,
                                    boxstyle="round,pad=0,rounding_size=0.12", fc=col, ec="none"))
    ax.text(4.1, 3.3, "só 1 em 10\ntem acesso a\nprodutos\nde apoio", fontsize=7.5, color=MUTED,
            va="center", linespacing=1.15)
    ax.text(0.65, 1.05, "Alinhamento manual: demorado e\ndependente da experiência do técnico.",
            fontsize=7.5, color=DARK, va="center", linespacing=1.2)

    arrow(ax, (6.45, 5.75), (7.15, 5.75), lw=2.2, ms=14)

    # coluna 2: solução
    box(ax, 7.3, 0.4, 9.4, 10.7, fc="white", ec=LGREY)
    ax.text(7.65, 10.55, "SOLUÇÃO", fontsize=9, fontweight="bold", color=GREEN, va="center")
    ax.text(7.65, 9.9, "Tamanhos-base + autoajuste + energia complementar", fontsize=9.5,
            fontweight="bold", color=DARK, va="center")
    put_img(ax, "render_lateral.png", 7.6, 1.2, 8.0)
    put_img(ax, "sola_explodida.png", 11.0, 5.3, 3.9, w=3.3)
    put_img(ax, "app_mockup.png", 14.5, 3.8, 5.4)
    labels = [(9.3, 0.75, "Prótese modular\nS · M · L · XL"),
              (12.65, 4.75, "Sola piezoelétrica\nsem chumbo (PVDF, ZnO)"),
              (15.35, 3.25, "App e\nalgoritmo")]
    for x, y, t in labels:
        ax.text(x, y, t, fontsize=7.5, color=DARK, ha="center", va="center", linespacing=1.15)
    ax.text(12.65, 2.3, "sensores inerciais,\nde pressão e de ângulo\n+ atuadores de\nalinhamento e rigidez",
            fontsize=7.5, color=MUTED, ha="center", va="center", linespacing=1.15)

    arrow(ax, (16.85, 5.75), (17.55, 5.75), lw=2.2, ms=14)

    # coluna 3: etapas e resultados
    box(ax, 17.7, 0.4, 6.0, 10.7)
    ax.text(18.05, 10.55, "COMO FUNCIONA", fontsize=9, fontweight="bold", color=GREEN, va="center")
    steps = [("Configuração inicial", "tamanho-base a partir dos dados pessoais"),
             ("Medição da marcha", "sensores medem cadência, simetria e carga"),
             ("Ajuste automático", "atuadores corrigem, com limites seguros"),
             ("Reavaliação contínua", "peso, idade, terreno; supervisão do técnico")]
    ys = [9.6, 8.3, 7.0, 5.7]
    ax.plot([18.35, 18.35], [ys[-1], ys[0]], color=GREEN_L, lw=1.6, zorder=1)
    for i, ((t, d), y) in enumerate(zip(steps, ys)):
        ax.add_patch(Circle((18.35, y), 0.33, fc=GREEN, ec="white", lw=1.2, zorder=4))
        ax.text(18.35, y, str(i + 1), fontsize=9, fontweight="bold", color="white", ha="center",
                va="center", zorder=5)
        ax.text(18.9, y + 0.2, t, fontsize=8.5, fontweight="bold", color=DARK, va="center")
        ax.text(18.9, y - 0.25, d, fontsize=6.8, color=MUTED, va="center")
    arrow(ax, (18.0, 5.7), (18.0, 9.6), color=GREEN_L, lw=1.0, ms=7, ls="--")
    ax.text(18.05, 4.1, "RESULTADOS ESPERADOS", fontsize=8, fontweight="bold", color=DARK, va="center")
    res = ["menos reajustes presenciais", "adaptação mais rápida", "produção em série, módulos reparáveis",
           "energia extra para os sensores"]
    for i, r in enumerate(res):
        y = 3.4 - i * 0.65
        ax.add_patch(Circle((18.2, y), 0.08, fc=GREEN, ec="none"))
        ax.text(18.45, y, r, fontsize=7.5, color=DARK, va="center")
    save(fig, "graphical_abstract.png")


# --------------------------------------------------------------- contexto
def fig_contexto():
    W, H = 15, 5.6
    fig, ax = canvas(W, H)
    ax.text(0.3, 5.2, "Pessoas com perda de membro nos EUA", fontsize=9, fontweight="bold", color=DARK)
    ax.text(0.3, 4.75, "milhões de pessoas", fontsize=8, color=MUTED)
    base, sc = 0.8, 0.85
    for x, v, lab, c in [(1.0, 1.6, "2005", GREY), (3.2, 3.6, "2050 (projeção)", GREEN)]:
        ax.add_patch(Rectangle((x, base), 1.6, v * sc, fc=c, ec="none"))
        ax.text(x + 0.8, base + v * sc + 0.25, f"{v:.1f}".replace(".", ","), fontsize=10,
                fontweight="bold", color=DARK, ha="center", va="center")
        ax.text(x + 0.8, base - 0.3, lab, fontsize=8, color=MUTED, ha="center", va="center")
    ax.plot([0.7, 5.1], [base, base], color=DARK, lw=0.7)
    arrow(ax, (2.75, 2.45), (3.1, 2.85), color=DARK, lw=0.8, ms=7)
    ax.text(5.5, 2.4, "× 2,25", fontsize=12, fontweight="bold", color=GREEN, va="center")
    ax.plot([7.6, 7.6], [0.4, 5.3], color=LGREY, lw=0.8)
    ax.text(8.0, 5.2, "Acesso a produtos de apoio (OMS)", fontsize=9, fontweight="bold", color=DARK)
    ax.text(8.0, 4.75, "por cada 10 pessoas que deles necessitam", fontsize=8, color=MUTED)
    for k in range(10):
        r, c = divmod(k, 5)
        px, py = 8.5 + c * 0.95, 3.3 - r * 1.35
        col = GREEN if k == 0 else GREY
        ax.add_patch(Circle((px, py + 0.5), 0.2, fc=col, ec="none"))
        ax.add_patch(FancyBboxPatch((px - 0.25, py - 0.25), 0.5, 0.6,
                                    boxstyle="round,pad=0,rounding_size=0.18", fc=col, ec="none"))
    ax.text(13.4, 2.9, "1", fontsize=22, fontweight="bold", color=GREEN, ha="center", va="center")
    ax.text(13.4, 1.9, "tem acesso", fontsize=8, color=MUTED, ha="center", va="center")
    save(fig, "fig_contexto.png")


# --------------------------------------------------------------- evolução
def fig_evolucao():
    W, H = 15, 6.4
    fig, ax = canvas(W, H)
    rows = [("1  Passiva", "alinhamento manual pelo técnico", GREY, DARK),
            ("2  Microprocessador", "amortecimento do joelho em tempo real (ex.: C-Leg)", "#9E9E9E", "white"),
            ("3  Motorizada", "atuadores dão impulso ativo na passada", GREEN_L, DARK),
            ("4  Ajuste por IA", "parâmetros e alinhamento ajustados por algoritmos", "#8DBE47", "white"),
            ("5  ADAPTIS", "tamanhos-base + autoajuste contínuo + sola piezoelétrica", GREEN, "white")]
    for i, (t, s, c, tc) in enumerate(rows):
        y = 5.1 - i * 1.18
        w = 9.0 + i * 1.35
        box(ax, 0.3, y, w, 1.0, fc=c, r=0.12)
        ax.text(0.6, y + 0.67, t, fontsize=9.5, fontweight="bold", color=tc, va="center")
        ax.text(0.6, y + 0.3, s, fontsize=8, color=tc, va="center")
    arrow(ax, (14.6, 0.4), (14.6, 6.0), color=MUTED, lw=1.0, ms=9)
    ax.text(14.35, 3.2, "grau de adaptação", fontsize=7.5, color=MUTED, rotation=90, ha="center",
            va="center")
    save(fig, "fig_evolucao.png")


# --------------------------------------------------------------- arquitetura
def fig_arquitetura():
    W, H = 16, 8.6
    fig, ax = canvas(W, H)
    put_img(ax, "render_lateral.png", 6.4, 0.5, 7.6)
    blocks = [  # x, y, n, titulo, texto, cor
        (0.3, 5.6, "1", "Sensores", "inerciais, de pressão e de ângulo:\ncadência, simetria, carga", GREEN),
        (0.3, 1.0, "3", "Sola piezoelétrica", "PVDF / ZnO, sem chumbo:\nenergia complementar (mW)", GREEN_L),
        (10.3, 5.6, "2", "Atuadores e estrutura", "comprimento, alinhamento,\nrigidez, amortecimento, ângulo do pé", GREEN),
        (10.3, 1.0, "4", "Eletrónica e aplicação", "compara com a marcha-alvo,\ndecide o ajuste, regista dados", DARK),
    ]
    for x, y, n, t, s, c in blocks:
        box(ax, x, y, 5.4, 2.1, fc=BG, ec=LGREY)
        ax.add_patch(Circle((x + 0.55, y + 1.5), 0.32, fc=c, ec="none"))
        ax.text(x + 0.55, y + 1.5, n, fontsize=9, fontweight="bold", color="white", ha="center", va="center")
        ax.text(x + 1.05, y + 1.5, t, fontsize=9.5, fontweight="bold", color=DARK, va="center")
        ax.text(x + 0.35, y + 0.6, s, fontsize=7.5, color=MUTED, va="center", linespacing=1.2)
    # ligações aos componentes da render
    for (x0, y0), (x1, y1) in [((5.7, 6.6), (7.6, 5.4)), ((5.7, 2.0), (7.6, 0.9)),
                               ((10.3, 6.6), (8.6, 6.3)), ((10.3, 2.0), (8.4, 3.3))]:
        ax.plot([x0, x1], [y0, y1], color=MUTED, lw=0.7, ls="--", zorder=2)
        ax.add_patch(Circle((x1, y1), 0.09, fc=MUTED, ec="none", zorder=4))
    # fluxos
    ax.text(8.0, 8.25, "dados de marcha  →  decisão  →  ajuste", fontsize=8, color=GREEN,
            fontweight="bold", ha="center", va="center")
    save(fig, "fig_arquitetura.png")


# --------------------------------------------------------------- potência
def fig_potencia():
    fig = plt.figure(figsize=(14 * CM, 5.2 * CM), dpi=300)
    ax = fig.add_axes([0.25, 0.22, 0.72, 0.74])
    labels = ["Calçado piezoelétrico\n(valor médio)", "Limite típico dos\npiezoelétricos",
              "Gerador de calcanhar", "Gerador de joelho"]
    vals = [8.3, 100, 2000, 2500]
    txt = ["≈ 8 mW", "≈ 100 mW", "≈ 2 W", "≈ 2,5 W"]
    cols = [GREEN, GREEN_L, GREY, GREY]
    ys = list(range(len(vals)))[::-1]
    ax.barh(ys, vals, color=cols, height=0.62)
    ax.set_xscale("log")
    ax.set_xlim(1, 30000)
    ax.set_yticks(ys)
    ax.set_yticklabels(labels, fontsize=8, color=DARK, linespacing=1.05)
    for y, v, t in zip(ys, vals, txt):
        ax.text(v * 1.3, y, t, va="center", fontsize=8.5, fontweight="bold", color=DARK)
    ax.set_xticks([1, 10, 100, 1000, 10000])
    ax.set_xticklabels(["1 mW", "10 mW", "100 mW", "1 W", "10 W"], fontsize=7.5, color=DARK)
    ax.set_xlabel("Potência recolhida (escala logarítmica)", fontsize=8, color=MUTED)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(MUTED)
        ax.spines[s].set_linewidth(0.6)
    ax.tick_params(axis="y", length=0)
    ax.tick_params(axis="x", which="both", length=2, width=0.5, colors=MUTED)
    ax.xaxis.set_minor_locator(matplotlib.ticker.NullLocator())
    save(fig, "fig_potencia.png")


# --------------------------------------------------------------- Gantt
TASKS = [
    ("A1", "Gestão, requisitos e conformidade", None),
    ("T1.1", "Coordenação e gestão do projeto", (1, 36)),
    ("T1.2", "Requisitos de utilizador e especificação", (1, 6)),
    ("T1.3", "Plano regulamentar, ética e RGPD", (3, 36)),
    ("A2", "Projeto mecânico modular e atuadores", None),
    ("T2.1", "Antropometria e tamanhos-base S–XL", (3, 9)),
    ("T2.2", "Projeto e simulação FEM da estrutura", (6, 15)),
    ("T2.3", "Atuadores e ensaios ISO 10328", (12, 24)),
    ("A3", "Sensorização e sola piezoelétrica", None),
    ("T3.1", "Sensores inerciais, de pressão e de ângulo", (4, 15)),
    ("T3.2", "Materiais sem chumbo e sola", (4, 21)),
    ("T3.3", "Gestão de energia e eletrónica", (12, 27)),
    ("A4", "Algoritmo de ajuste e aplicação", None),
    ("T4.1", "Base de dados e marcha-alvo", (6, 18)),
    ("T4.2", "Algoritmo de ajuste seguro", (12, 30)),
    ("T4.3", "Aplicação e interface clínica", (15, 30)),
    ("A5", "Integração, validação e ensaios", None),
    ("T5.1", "Integração do protótipo (TRL 4)", (18, 24)),
    ("T5.2", "Ensaios em laboratório de marcha", (22, 30)),
    ("T5.3", "Estudo-piloto com utilizadores", (28, 36)),
    ("A6", "Comunicação, divulgação e exploração", None),
    ("T6.1", "Website, eventos e demonstrações", (1, 36)),
    ("T6.2", "Publicações científicas", (12, 36)),
    ("T6.3", "Propriedade intelectual e plano de negócio", (18, 36)),
]
MILESTONES = [(9, "M1"), (15, "M2"), (21, "M3"), (24, "M4"), (30, "M5"), (36, "M6")]


def fig_gantt():
    n = len(TASKS)
    W, H = 16.5, 0.42 * n + 2.1
    fig, ax = canvas(W, H)
    x0, x1 = 6.6, 16.3
    mw = (x1 - x0) / 36
    top = H - 1.05
    # cabeçalho anos e meses
    for yr in range(3):
        xa = x0 + yr * 12 * mw
        box(ax, xa + 0.02, top + 0.5, 12 * mw - 0.04, 0.42, fc=DARK, r=0.05)
        ax.text(xa + 6 * mw, top + 0.71, f"Ano {yr + 1}", fontsize=7.5, fontweight="bold", color="white",
                ha="center", va="center")
    for m in range(1, 37):
        if m % 3 == 0 or m == 1:
            ax.text(x0 + (m - 0.5) * mw, top + 0.25, str(m), fontsize=5.5, color=MUTED, ha="center",
                    va="center")
    for i, (code, name, span) in enumerate(TASKS):
        y = top - (i + 1) * 0.42
        if span is None:
            ax.add_patch(Rectangle((0.2, y), x1 - 0.2, 0.42, fc=LGREY, ec="none"))
            ax.text(0.3, y + 0.21, f"{code}  {name}", fontsize=7, fontweight="bold", color=DARK, va="center")
            sub = [t[2] for t in TASKS[i + 1:i + 4] if t[2]]
            a, b = min(s[0] for s in sub), max(s[1] for s in sub)
            ax.add_patch(Rectangle((x0 + (a - 1) * mw, y + 0.15), (b - a + 1) * mw, 0.12, fc=DARK, ec="none"))
        else:
            ax.text(0.45, y + 0.21, code, fontsize=6.5, color=MUTED, va="center")
            ax.text(1.25, y + 0.21, name, fontsize=6.5, color=DARK, va="center")
            a, b = span
            box(ax, x0 + (a - 1) * mw + 0.01, y + 0.08, (b - a + 1) * mw - 0.02, 0.26, fc=GREEN, r=0.06)
    for m in range(0, 37, 3):
        ax.plot([x0 + m * mw] * 2, [top - n * 0.42, top + 0.42], color=LGREY if m % 12 else GREY,
                lw=0.4 if m % 12 else 0.8, zorder=0)
    yb = top - n * 0.42
    for m, lab in MILESTONES:
        xm = x0 + m * mw - 0.5 * mw
        ax.plot([xm, xm], [yb, top], color="#C0392B", lw=0.6, ls=(0, (2, 2)), zorder=5)
        ax.add_patch(plt.Polygon([[xm, yb - 0.05], [xm + 0.14, yb - 0.22], [xm, yb - 0.39],
                                  [xm - 0.14, yb - 0.22]], fc="#C0392B", ec="none"))
        ax.text(xm, yb - 0.6, lab, fontsize=6.5, fontweight="bold", color="#C0392B", ha="center", va="center")
    save(fig, "gantt.png")


if __name__ == "__main__":
    graphical_abstract()
    fig_contexto()
    fig_evolucao()
    fig_arquitetura()
    fig_potencia()
    fig_gantt()
    print("ok")
