"""Gera video/resumo_projeto.mp4: resumo animado do TP (1920x1080, 24 fps, sem áudio).

Cada cena é uma função draw(fig, t, s): t = segundos desde o início da cena.
Os quadros são desenhados com matplotlib e enviados crus ao ffmpeg.
Quando a animação de uma cena termina, o último quadro é reaproveitado
(cache), o que deixa a renderização rápida.
O texto de narração de cada cena está em video/roteiro.md.

Uso (na raiz do repositório):
  python -m video.gerar_video
"""

from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
SAIDA = RAIZ / "video" / "resumo_projeto.mp4"
GR = RAIZ / "grafos" / "scikit-learn"
W, H, FPS = 1920, 1080, 24

# Paleta (referência validada): superfície clara, tintas de texto e slots categóricos 1 e 2.
BG, TXT, TXT2, GRID = "#ffffff", "#191919", "#666666", "#e6e6e6"
AZUL, LARANJA, AZUL_CLARO = "#257de0", "#f47230", "#cce3fd"

plt.rcParams.update({"font.family": "Inter", "font.size": 22, "text.color": TXT})

REL = json.loads((RAIZ / "data" / "parse_report.json").read_text())
STATS = json.loads((GR / "estatisticas.json").read_text())
GRAFOS = ["discussoes", "issues", "revisao", "consolidado"]
RES = {g: (GR / g / "resultados.md").read_text(encoding="utf-8") for g in GRAFOS}
RESUMO = (GR / "resumo.md").read_text(encoding="utf-8")


def num(texto: str, rotulo: str) -> float:
    """Valor da linha '| rotulo | valor |' de um resultados.md."""
    m = re.search(re.escape(rotulo) + r" \| ([-0-9.]+)", texto)
    return float(m.group(1))


def q_modularidade(g: str) -> tuple[float, float]:
    m = re.search(r"Modularidade Q = ([-0-9.]+) ± ([0-9.]+)", RES[g])
    return float(m.group(1)), float(m.group(2))


def maiores_comunidades(g: str) -> list[int]:
    bloco = RES[g].split("## Comunidades")[1]
    return [int(x) for x in re.findall(r"^\| \d+ \| (\d+) \|", bloco, re.M)]


def spearman_consolidado(g: str) -> float:
    linha = next(l for l in RESUMO.splitlines() if l.startswith("| **consolidado**"))
    cel = [c.strip() for c in linha.strip("|").split("|")][1:]
    return float(cel[GRAFOS.index(g)].split("/")[0])


def top_grau(g: str, qual: str, k: int = 5) -> list[tuple[str, float]]:
    soma: dict[str, float] = {}
    with open(GR / g / "arestas.csv", encoding="utf-8") as f:
        next(f)
        for linha in f:
            o, d, w = linha.rstrip("\n").split(",")
            chave = o if qual == "saida" else d
            soma[chave] = soma.get(chave, 0) + float(w)
    return sorted(soma.items(), key=lambda x: -x[1])[:k]


def br(x: float, casas: int = 2) -> str:
    return f"{x:,.{casas}f}".replace(",", "X").replace(".", ",").replace("X", ".")


# ---------------------------------------------------------------- utilidades
def ease(x: float) -> float:
    x = min(max(x, 0.0), 1.0)
    return 1 - (1 - x) ** 3


def fade(t: float, start: float, dur: float = 0.6) -> float:
    return ease((t - start) / dur)


def titulo(fig, texto: str, t: float, sub: str | None = None) -> None:
    a = fade(t, 0)
    fig.text(0.06, 0.885, texto, fontsize=46, weight="bold", alpha=a, va="center")
    fig.add_artist(plt.Line2D([0.06, 0.06 + 0.12 * a], [0.835, 0.835], color=AZUL, lw=5, transform=fig.transFigure))
    if sub:
        fig.text(0.06, 0.79, sub, fontsize=24, color=TXT2, alpha=fade(t, 0.3), va="center")


def legenda(fig, texto: str, t: float, start: float = 1.0) -> None:
    """Faixa inferior com a mensagem principal da cena (o vídeo não tem áudio)."""
    a = fade(t, start)
    fig.patches.append(FancyBboxPatch((0.06, 0.045), 0.88, 0.085, boxstyle="round,pad=0,rounding_size=0.012",
                                      transform=fig.transFigure, fc="#f3f7fd", ec="none", alpha=a))
    fig.text(0.08, 0.0875, texto, fontsize=23, va="center", alpha=a)


def caixa(fig, x, y, w, h, texto, a, cor=AZUL, fs=24, sub=None):
    fig.patches.append(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.015",
                                      transform=fig.transFigure, fc=cor, ec="none", alpha=a))
    if sub:
        fig.text(x + w / 2, y + h * 0.62, texto, ha="center", va="center", color="white", fontsize=fs, weight="bold", alpha=a)
        fig.text(x + w / 2, y + h * 0.3, sub, ha="center", va="center", color="white", fontsize=fs - 6, alpha=a)
    else:
        fig.text(x + w / 2, y + h / 2, texto, ha="center", va="center", color="white", fontsize=fs, weight="bold", alpha=a)


def seta(fig, p0, p1, a, cor=TXT2):
    fig.patches.append(FancyArrowPatch(p0, p1, transform=fig.transFigure, arrowstyle="-|>", mutation_scale=28,
                                       lw=3, color=cor, alpha=a))


def bullets(fig, itens, x, y0, t, start=0.6, passo=0.5, dy=0.075, fs=28):
    for i, s in enumerate(itens):
        a = fade(t, start + i * passo)
        fig.text(x - 0.02 * (1 - a), y0 - i * dy, "•  " + s, fontsize=fs, alpha=a, va="center")


def barras(ax, nomes, valores, t, cor=AZUL, fmt="{:.0f}", start=0.3, maxv=None):
    """Barras horizontais de uma série: sem legenda, rótulo direto, grade recessiva."""
    k = ease((t - start) / 1.2)
    maxv = maxv or max(valores)
    y = np.arange(len(nomes))[::-1]
    ax.barh(y, [v * k for v in valores], color=cor, height=0.62)
    for yi, v, n in zip(y, valores, nomes):
        ax.text(-maxv * 0.02, yi, n, ha="right", va="center", fontsize=22)
        ax.text(v * k + maxv * 0.02, yi, fmt.format(v * k).replace(".", ","), va="center", fontsize=21, color=TXT2)
    ax.set_xlim(0, maxv * 1.22)
    ax.set_ylim(-0.6, len(nomes) - 0.4)
    ax.axis("off")


# --------------------------------------------------------------------- cenas
def c_capa(fig, t):
    fig.patches.append(FancyBboxPatch((0, 0), 1, 1, transform=fig.transFigure, fc=AZUL, ec="none", boxstyle="square,pad=0"))
    fig.text(0.08, 0.62, "Quem colabora com quem\nno scikit-learn?", fontsize=72, weight="bold", color="white",
             alpha=fade(t, 0.2, 0.9), va="center", linespacing=1.15)
    fig.text(0.08, 0.40, "Redes de interação entre usuários no GitHub, com uma biblioteca de grafos própria",
             fontsize=30, color="white", alpha=fade(t, 0.9))
    fig.text(0.08, 0.2, "Teoria de Grafos e Computabilidade  ·  PUC Minas  ·  2026/2", fontsize=24, color="white", alpha=fade(t, 1.4))
    fig.text(0.08, 0.15, "Lucas  ·  Sara Alves  ·  Beatriz Santos", fontsize=24, color="white", alpha=fade(t, 1.6))


def c_objetivo(fig, t):
    titulo(fig, "O trabalho em duas etapas", t)
    caixa(fig, 0.06, 0.40, 0.40, 0.30, "Etapa 1", fade(t, 0.4), AZUL, 34,
          "biblioteca de grafos direcionados\nsimples, feita do zero")
    caixa(fig, 0.54, 0.40, 0.40, 0.30, "Etapa 2", fade(t, 1.2), LARANJA, 34,
          "rede de colaboração do\nscikit-learn no GitHub")
    seta(fig, (0.47, 0.55), (0.53, 0.55), fade(t, 1.0))
    fig.text(0.06, 0.29, "Regra do enunciado: nada de NetworkX, igraph ou similares, tudo implementado pelo grupo.",
             fontsize=26, color=TXT2, alpha=fade(t, 2.0))
    legenda(fig, "A biblioteca da Etapa 1 é a base obrigatória de todos os grafos e algoritmos da Etapa 2.", t, 2.6)


def c_biblioteca(fig, t):
    titulo(fig, "Etapa 1: a biblioteca grafolib", t, "Uma interface, duas representações")
    caixa(fig, 0.33, 0.58, 0.34, 0.12, "AbstractGraph", fade(t, 0.4), TXT, 30)
    caixa(fig, 0.12, 0.33, 0.32, 0.14, "Matriz de adjacência", fade(t, 1.0), AZUL, 26, "O(1) por aresta · O(n²) memória")
    caixa(fig, 0.56, 0.33, 0.32, 0.14, "Lista de adjacência", fade(t, 1.3), LARANJA, 26, "sucessores e predecessores · O(n+m)")
    seta(fig, (0.45, 0.575), (0.30, 0.475), fade(t, 1.0))
    seta(fig, (0.55, 0.575), (0.70, 0.475), fade(t, 1.3))
    fig.text(0.12, 0.24, "Sem laços nem arestas múltiplas  ·  exceções para operações inválidas  ·  exportação GEXF para o Gephi",
             fontsize=23, color=TXT2, alpha=fade(t, 2.0))
    legenda(fig, "Testes comparam as duas classes com operações aleatórias: as respostas precisam ser idênticas.", t, 2.6)


def c_pipeline(fig, t):
    titulo(fig, "Etapa 2: do GitHub ao grafo", t, "scikit-learn/scikit-learn  ·  12 meses: dez/2025 a nov/2026")
    etapas = [("Coletor", "API REST\nJSON bruto"), ("Parser", "regras e\ndescartes"), ("Builder", "4 grafos\nda grafolib"),
              ("Algoritmos", "PageRank\ncomunidades"), ("Gephi", "GEXF e\nfiguras")]
    for i, (a_, b_) in enumerate(etapas):
        x = 0.06 + i * 0.18
        al = fade(t, 0.5 + i * 0.45)
        caixa(fig, x, 0.42, 0.15, 0.22, a_, al, AZUL if i % 2 == 0 else LARANJA, 26, b_)
        if i:
            seta(fig, (x - 0.028, 0.53), (x - 0.004, 0.53), al)
    legenda(fig, "Coleta retomável e separada da análise: tudo é reproduzível a partir dos dados salvos.", t, 3.0)


def c_dados(fig, t):
    titulo(fig, "Os dados coletados", t, "Eventos mantidos depois da limpeza")
    k = REL["kept"]
    itens = [("comentários", k["comment"]), ("reviews", k["review"]), ("itens abertos", k["open"]),
             ("merges", k["merge"]), ("issues fechadas", k["close"])]
    for i, (nome, v) in enumerate(itens):
        x = 0.06 + i * 0.18
        p = ease((t - 0.4 - i * 0.25) / 1.5)
        fig.text(x, 0.60, f"{int(v * p):,}".replace(",", "."), fontsize=58, weight="bold", color=AZUL, alpha=min(1, p * 3))
        fig.text(x, 0.53, nome, fontsize=24, color=TXT2, alpha=min(1, p * 3))
    d = REL["discarded"]
    fig.text(0.06, 0.38, "Descartados", fontsize=28, weight="bold", alpha=fade(t, 2.2))
    desc = (f"{d['self_comment'] + d['self_review'] + d['self_close'] + d['self_merge']:,} autointerações (laços são proibidos)   ·   "
            f"{d['bot']:,} eventos de bots   ·   {d['deleted_account']} contas excluídas").replace(",", ".")
    fig.text(0.06, 0.31, desc, fontsize=24, color=TXT2, alpha=fade(t, 2.5))
    legenda(fig, "Bots saem da rede, inclusive o scikit-learn-bot, que não tem o sufixo [bot] no login.", t, 3.2)


def c_modelagem(fig, t):
    titulo(fig, "Como uma interação vira aresta", t, "u → v  significa: u agiu sobre algo que v abriu")
    linhas = [("comentário", "Discussões", "2"), ("fechar issue", "Issues", "3"), ("review", "Revisão", "4"),
              ("merge", "Revisão", "5"), ("soma de tudo", "Consolidado", "Σ")]
    fig.text(0.10, 0.68, "Interação", fontsize=24, color=TXT2, alpha=fade(t, 0.4))
    fig.text(0.42, 0.68, "Grafo", fontsize=24, color=TXT2, alpha=fade(t, 0.4))
    fig.text(0.70, 0.68, "Peso", fontsize=24, color=TXT2, alpha=fade(t, 0.4))
    for i, (a_, b_, c_) in enumerate(linhas):
        al = fade(t, 0.7 + i * 0.35)
        y = 0.60 - i * 0.075
        fig.text(0.10, y, a_, fontsize=30, alpha=al, va="center")
        fig.text(0.42, y, b_, fontsize=30, alpha=al, va="center")
        fig.text(0.70, y, c_, fontsize=34, weight="bold", color=AZUL, alpha=al, va="center")
    legenda(fig, "Pesos acumulam no mesmo par: duas reviews e um merge de ana no PR de beto = 4 + 4 + 5 = 13.", t, 2.8)


def c_tabela(fig, t):
    titulo(fig, "Os quatro grafos", t, f"Mesmo mapa de usuários nos quatro: {STATS['consolidado']['V']:,} pessoas".replace(",", "."))
    cols = ["Grafo", "Vértices ativos", "Arestas", "Densidade", "Maior componente"]
    xs = [0.08, 0.30, 0.50, 0.65, 0.82]
    for x, c in zip(xs, cols):
        fig.text(x, 0.68, c, fontsize=24, color=TXT2, alpha=fade(t, 0.3), ha="left" if x == 0.08 else "center")
    nomes = {"discussoes": "Discussões", "issues": "Issues", "revisao": "Revisão", "consolidado": "Consolidado"}
    for i, (g, nome) in enumerate(nomes.items()):
        s, al, y = STATS[g], fade(t, 0.6 + i * 0.35), 0.585 - i * 0.09
        fig.add_artist(plt.Line2D([0.07, 0.93], [y + 0.045, y + 0.045], color=GRID, lw=1.5, alpha=al, transform=fig.transFigure))
        vals = [nome, br(s['V_ativos'], 0), br(s['E'], 0), br(s['densidade'], 5), br(s['maior_componente'], 0)]
        for x, v in zip(xs, vals):
            fig.text(x, y, v, fontsize=30, alpha=al, va="center", ha="left" if x == 0.08 else "center",
                     weight="bold" if x == 0.08 else "normal")
    legenda(fig, "Redes esparsas: cada pessoa fala com poucas outras, mas quase todas estão num componente gigante.", t, 2.4)


def cena_figura(nome, titulo_txt, sub, msg, zoom=(1.25, 1.4)):
    img = plt.imread(GR / nome / "figura.png")

    def draw(fig, t):
        titulo(fig, titulo_txt, t, sub)
        z = zoom[0] + (zoom[1] - zoom[0]) * min(t / 9, 1)  # zoom lento (a figura original tem margem branca)
        h, w = img.shape[:2]
        cw, ch = w / z, h / z
        ax = fig.add_axes([0.2, 0.145, 0.6, 0.66])
        ax.imshow(img, alpha=fade(t, 0.3))
        ax.set_xlim((w - cw) / 2, (w + cw) / 2)
        ax.set_ylim((h + ch) / 2, (h - ch) / 2)
        ax.axis("off")
        legenda(fig, msg, t, 1.5)
    return draw


def c_algoritmos(fig, t):
    titulo(fig, "Dois algoritmos, implementados à mão", t)
    caixa(fig, 0.06, 0.36, 0.42, 0.36, "", fade(t, 0.3), AZUL)
    fig.text(0.27, 0.65, "PageRank ponderado", ha="center", fontsize=34, weight="bold", color="white", alpha=fade(t, 0.3))
    fig.text(0.27, 0.52, r"$PR(v)=\frac{1-d}{N}+d\sum_{u\to v}PR(u)\,\frac{w(u,v)}{W_{out}(u)}$", ha="center",
             fontsize=32, color="white", alpha=fade(t, 0.6))
    fig.text(0.27, 0.41, "d = 0,85 · original: quem recebe · transposto: quem age", ha="center", fontsize=21,
             color="white", alpha=fade(t, 0.9))
    caixa(fig, 0.52, 0.36, 0.42, 0.36, "", fade(t, 1.2), LARANJA)
    fig.text(0.73, 0.65, "Propagação de rótulos", ha="center", fontsize=34, weight="bold", color="white", alpha=fade(t, 1.2))
    fig.text(0.73, 0.53, "cada pessoa adota o rótulo de maior peso\nentre os vizinhos, até estabilizar",
             ha="center", fontsize=24, color="white", alpha=fade(t, 1.5), va="center")
    fig.text(0.73, 0.41, "10 seeds · qualidade medida pela modularidade Q", ha="center", fontsize=21, color="white", alpha=fade(t, 1.8))
    legenda(fig, "Os dois foram validados com contas feitas no papel em grafos pequenos (estrela, ciclo, triângulos).", t, 2.6)


def c_papeis(fig, t):
    titulo(fig, "Quem age e quem recebe", t, "Grafo consolidado · grau ponderado (soma dos pesos)")
    sai, ent = top_grau("consolidado", "saida"), top_grau("consolidado", "entrada")
    m = max(v for _, v in sai)
    ax1 = fig.add_axes([0.16, 0.2, 0.30, 0.48])
    barras(ax1, [n for n, _ in sai], [v for _, v in sai], t, AZUL, maxv=m)
    fig.text(0.06, 0.72, "Mais AGE (saída): revisa, comenta, integra", fontsize=25, weight="bold", alpha=fade(t, 0.2))
    ax2 = fig.add_axes([0.64, 0.2, 0.30, 0.48])
    barras(ax2, [n for n, _ in ent], [v for _, v in ent], t, LARANJA, start=0.9, maxv=m)
    fig.text(0.53, 0.72, "Mais RECEBE (entrada): trabalho que atrai atenção", fontsize=25, weight="bold", alpha=fade(t, 0.8))
    legenda(fig, "Poucos mantenedores fazem a maior parte do trabalho; quem recebe são autores de PRs muito revisados.", t, 2.6)


def c_volume(fig, t):
    titulo(fig, "Volume não é importância", t, "Spearman entre itens abertos (volume) e PageRank, por grafo")
    nomes = ["Discussões", "Issues", "Revisão", "Consolidado"]
    vals = [num(RES[g], "Spearman PageRank × volume (itens abertos)") for g in GRAFOS]
    ax = fig.add_axes([0.2, 0.22, 0.6, 0.46])
    barras(ax, nomes, vals, t, AZUL, fmt="{:.2f}", maxv=1.0)
    legenda(fig, "Correlações fracas: abrir muitas issues e PRs não coloca ninguém no centro da rede.", t, 2.0)


def c_soma(fig, t):
    titulo(fig, "O que o consolidado esconde", t, "Spearman entre o PageRank do consolidado e o de cada grafo")
    ax = fig.add_axes([0.2, 0.30, 0.6, 0.38])
    barras(ax, ["Discussões", "Revisão", "Issues"], [spearman_consolidado(g) for g in ("discussoes", "revisao", "issues")],
           t, AZUL, fmt="{:.2f}", maxv=1.0)
    legenda(fig, "Discussões alcançam muito mais gente e ditam a ordem geral; o topo do ranking vem da revisão.", t, 2.0)


def c_comunidades(fig, t):
    titulo(fig, "Comunidades", t, "Propagação de rótulos, 10 seeds, modularidade Q")
    qr, qd, qi = q_modularidade("revisao"), q_modularidade("discussoes"), q_modularidade("issues")
    cr, cd = maiores_comunidades("revisao"), maiores_comunidades("discussoes")
    itens = [("Revisão", f"Q = {br(qr[0])}",
              f"um único núcleo de {cr[0]} das {STATS['revisao']['V_ativos']} pessoas: os mesmos mantenedores revisam tudo"),
             ("Discussões", f"Q = {br(qd[0])} ± {br(qd[1])}", f"dois grupos grandes ({cd[0]} e {cd[1]}), mas instáveis entre seeds"),
             ("Issues", f"Q = {br(qi[0])}", "alto porque o grafo é formado por estrelas em torno de poucos triadores, não por equipes")]
    for i, (g, q, txt) in enumerate(itens):
        al, y = fade(t, 0.5 + i * 0.8), 0.64 - i * 0.15
        fig.text(0.08, y, g, fontsize=32, weight="bold", alpha=al, va="center")
        fig.text(0.27, y, q, fontsize=32, color=AZUL, weight="bold", alpha=al, va="center")
        fig.text(0.08, y - 0.055, txt, fontsize=24, color=TXT2, alpha=al, va="center")
    legenda(fig, "Não há divisão clara por módulos: o scikit-learn funciona com um núcleo central de revisores.", t, 3.0)


def c_robustez(fig, t):
    titulo(fig, "E se tirarmos os pesos?", t, "Spearman entre PageRank com e sem pesos")
    ax = fig.add_axes([0.2, 0.24, 0.6, 0.44])
    barras(ax, ["Discussões", "Issues", "Revisão", "Consolidado"],
           [num(RES[g], "Spearman PageRank com peso × sem peso") for g in GRAFOS], t, AZUL, fmt="{:.2f}", maxv=1.0)
    legenda(fig, "Os rankings quase não mudam: as conclusões não dependem dos pesos 2, 3, 4 e 5 escolhidos.", t, 2.0)


def c_limites(fig, t):
    titulo(fig, "Limitações", t)
    bullets(fig, ["Conversas fora do GitHub (e-mail, Discord, reuniões) não aparecem",
                  "Recorte de 12 meses: outro período pode mudar o ranking",
                  "Alvo de cada evento = autor do item, não quem comentou antes",
                  "Bots sem marcação podem sobrar; contas múltiplas não são unidas"], 0.08, 0.66, t)


def c_fim(fig, t):
    fig.patches.append(FancyBboxPatch((0, 0), 1, 1, transform=fig.transFigure, fc=AZUL, ec="none", boxstyle="square,pad=0"))
    fig.text(0.08, 0.80, "Conclusões", fontsize=56, weight="bold", color="white", alpha=fade(t, 0.2))
    for i, s in enumerate(["Um núcleo pequeno de mantenedores concentra revisão e integração",
                           "Volume de atividade e centralidade são coisas diferentes",
                           "Somar todas as interações esconde os papéis de cada pessoa",
                           "Biblioteca própria, testada, sustentando toda a análise"]):
        fig.text(0.08, 0.64 - i * 0.09, "•  " + s, fontsize=32, color="white", alpha=fade(t, 0.8 + i * 0.5))
    fig.text(0.08, 0.14, "Código, dados e grafos: github.com/paraenseembh/grafos_scikitlearn", fontsize=24,
             color="white", alpha=fade(t, 3.0))


CENAS = [  # (função, duração em s, segundos de animação antes de o quadro ficar estático)
    (c_capa, 7, 2.5), (c_objetivo, 9, 3.3), (c_biblioteca, 10, 3.3), (c_pipeline, 10, 3.7),
    (c_dados, 11, 4.0), (c_modelagem, 10, 3.5), (c_tabela, 10, 3.1),
    (cena_figura("discussoes", "Grafo de discussões", "Comentários em issues e PRs · peso 2",
                 f"O maior e mais espalhado: {br(STATS['discussoes']['V_ativos'], 0)} pessoas, muitas com um único comentário."), 9, 9),
    (cena_figura("issues", "Grafo de issues", "Quem fecha a issue de quem · peso 3",
                 "Estrelas: poucos mantenedores fazem a triagem de muitas issues de pessoas diferentes.", (1.0, 1.12)), 9, 9),
    (cena_figura("revisao", "Grafo de revisão", "Reviews (4) e merges (5)",
                 "O controle de qualidade: poucos revisores no centro, muitos autores de PR em volta.", (1.35, 1.5)), 9, 9),
    (cena_figura("consolidado", "Grafo consolidado", "Soma de todas as interações",
                 "Visão geral: tamanho = PageRank, cor = comunidade."), 9, 9),
    (c_algoritmos, 10, 3.4), (c_papeis, 12, 3.4), (c_volume, 9, 2.6), (c_soma, 9, 2.6),
    (c_comunidades, 11, 3.6), (c_robustez, 8, 2.6), (c_limites, 9, 2.6), (c_fim, 10, 3.6),
]


def render(cena, t) -> np.ndarray:
    fig = plt.figure(figsize=(W / 100, H / 100), dpi=100, facecolor=BG)
    cena(fig, t)
    fig.canvas.draw()
    buf = np.asarray(fig.canvas.buffer_rgba())[:, :, :3].copy()
    plt.close(fig)
    return buf


def main() -> None:
    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    proc = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
         "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
         "-movflags", "+faststart", str(SAIDA)], stdin=subprocess.PIPE)
    branco = np.full((H, W, 3), 255, np.uint8)
    total = 0
    for i, (cena, dur, anim) in enumerate(CENAS):
        n = int(dur * FPS)
        cache = None
        for f in range(n):
            t = f / FPS
            if t <= anim or cache is None:
                cache = render(cena, t)
            frame = cache
            fin = (n - f) / FPS  # transição: fade para branco nos últimos 0,35 s
            if fin < 0.35 and i < len(CENAS) - 1:
                k = fin / 0.35
                frame = (cache * k + branco * (1 - k)).astype(np.uint8)
            proc.stdin.write(frame.tobytes())
        total += dur
        print(f"cena {i + 1}/{len(CENAS)} ({cena.__name__}) ok, {total}s")
    proc.stdin.close()
    proc.wait()
    print(f"vídeo: {SAIDA} ({total}s)")


if __name__ == "__main__":
    main()
