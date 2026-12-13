"""Layout força-dirigida (Fruchterman e Reingold, 1991), implementado à mão.

Serve só para DESENHAR as figuras PNG. Não é usado em nenhuma análise.
A versão final das figuras do relatório deve vir do Gephi (ForceAtlas2);
estas imagens são uma prévia reproduzível direto do Python.

Ideia: arestas puxam (força de atração d²/k), todos os pares se empurram
(força de repulsão k²/d) e a "temperatura" limita o deslocamento a cada
iteração, diminuindo até o desenho estabilizar.
O grafo é tratado como não direcionado para o desenho. Acrescentamos uma
gravidade fraca (como no ForceAtlas2) para manter componentes desconexos perto.
"""

from __future__ import annotations

import numpy as np


def fruchterman_reingold(
    n: int, edges: list[tuple[int, int, float]], iterations: int = 300, seed: int = 0,
    gravity: float = 2.0,
) -> np.ndarray:
    rng = np.random.default_rng(seed)
    pos = rng.random((n, 2))
    if n <= 1:
        return pos
    k = np.sqrt(1.0 / n)  # distância "ideal" entre vértices
    t = 0.1  # temperatura inicial
    cool = t / (iterations + 1)
    src = np.array([u for u, _, _ in edges], dtype=int)
    dst = np.array([v for _, v, _ in edges], dtype=int)
    # peso entra de forma amortecida (log) para que arestas fortes aproximem mais
    w = np.log1p(np.array([x for _, _, x in edges], dtype=float)) if edges else np.zeros(0)
    for _ in range(iterations):
        delta = pos[:, None, :] - pos[None, :, :]
        dist = np.linalg.norm(delta, axis=-1)
        np.fill_diagonal(dist, 1.0)
        dist = np.maximum(dist, 1e-3)
        disp = (delta / dist[..., None] * (k * k / dist)[..., None]).sum(axis=1)  # repulsão
        if len(src):
            d = pos[src] - pos[dst]
            dl = np.maximum(np.linalg.norm(d, axis=1), 1e-3)
            f = (d / dl[:, None]) * (dl * dl / k * w)[:, None]  # atração
            np.add.at(disp, src, -f)
            np.add.at(disp, dst, f)
        # gravidade fraca para o centro: sem ela, componentes desconexos
        # (comuns no grafo de issues) são empurrados para longe do desenho
        disp -= gravity * (pos - pos.mean(axis=0))
        length = np.maximum(np.linalg.norm(disp, axis=1), 1e-9)
        pos += disp / length[:, None] * np.minimum(length, t)[:, None]
        t -= cool
    pos -= pos.mean(axis=0)
    scale = np.abs(pos).max()
    return pos / scale if scale > 0 else pos
