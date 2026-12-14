# Figuras do Gephi para o relatório

## Jeito automático (recomendado)

Na raiz do repositório:

```bash
bash grafos/gephi/gerar_figuras.sh
```

O script usa o **Gephi Toolkit** (o Gephi sem interface) para abrir cada `.gexf`, tirar os
isolados, rodar o ForceAtlas2, aplicar tamanho por PageRank e cor por comunidade e exportar os
quatro PNG nesta pasta. Precisa de Java 11+; em Linux sem tela, também do `xvfb-run`. Na primeira
vez ele baixa o toolkit (~80 MB) do Maven Central e confere o SHA-1.

## Jeito manual (pelo Gephi)

O relatório procura estes quatro arquivos nesta pasta. Enquanto eles não existirem, o PDF
mostra um quadro vermelho "FIGURA DO GEPHI PENDENTE" no lugar de cada um.

| Arquivo a salvar aqui | Abrir no Gephi |
|---|---|
| `discussoes.png` | `grafos/scikit-learn/discussoes/grafo.gexf` |
| `issues.png` | `grafos/scikit-learn/issues/grafo.gexf` |
| `revisao.png` | `grafos/scikit-learn/revisao/grafo.gexf` |
| `consolidado.png` | `grafos/scikit-learn/consolidado/grafo.gexf` |

## Passo a passo (Gephi 0.10)

1. **Arquivo → Abrir** o `.gexf`. Na janela de importação, confirme *Grafo direcionado* e clique em OK.
2. **Tirar os isolados** (o mapa de usuários é global, então cada grafo tem vértices sem aresta):
   painel *Filtros* → *Topologia* → *Grau* (Degree Range) → arraste para o painel de consultas,
   ajuste o mínimo para 1 e clique em *Filtrar*.
3. **Tamanho = PageRank**: painel *Aparência* → *Nós* → ícone de tamanho → *Ranking* → `pagerank`
   → mínimo 4, máximo 40 → *Aplicar*.
4. **Cor = comunidade**: *Aparência* → *Nós* → ícone de cor → *Partição* → `comunidade` → *Aplicar*.
5. **Layout**: painel *Distribuição* → *ForceAtlas 2*, marque *Prevenir sobreposição* (Prevent Overlap)
   e *Dissuadir hubs* (Dissuade Hubs) → *Executar*; pare quando estabilizar (≈ 30 s).
6. **Rótulos** (opcional, só os maiores): aba *Visualização* → mostre rótulos e use
   *Tamanho do rótulo proporcional ao nó*.
7. **Exportar**: aba *Visualização* → *Exportar* → **PNG**, fundo branco, 2000 px de largura,
   com o nome da tabela acima, nesta pasta.

Os `.gexf` já trazem também `pagerank_transposto`, `grau_entrada_pond`, `grau_saida_pond` e
`vertex_weight` (itens abertos), caso queiram outras versões.

Depois de salvar as imagens aqui, recompilem o relatório (no Overleaf, enviem também a pasta
`figuras/`). As imagens ficam limitadas a 9,2 cm de altura (a figura ocupa uma página inteira) para o texto continuar com no máximo
15 páginas.
