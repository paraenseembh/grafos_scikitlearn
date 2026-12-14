#!/usr/bin/env bash
# Gera relatorio/figuras/{discussoes,issues,revisao,consolidado}.png com o Gephi Toolkit,
# sem abrir o Gephi. Rodar na raiz do repositório:  bash grafos/gephi/gerar_figuras.sh
#
# Requisitos: Java 11+ (javac) e, em Linux sem tela, o xvfb-run (pacote xvfb).
# O jar do Gephi Toolkit (~80 MB) é baixado do Maven Central na primeira execução
# e conferido pelo SHA-1 publicado; ele não é versionado (grafos/gephi/lib está no .gitignore).
set -euo pipefail
cd "$(dirname "$0")"
JAR=lib/gephi-toolkit-0.10.1-all.jar
URL=https://repo1.maven.org/maven2/org/gephi/gephi-toolkit/0.10.1/gephi-toolkit-0.10.1-all.jar
SHA1=c21175135133d1f9a70f3cf3b7b8cae9c62ba1c6

if [ ! -f "$JAR" ]; then
  mkdir -p lib
  echo "baixando Gephi Toolkit 0.10.1..."
  curl -fSL --retry 4 --retry-delay 20 -o "$JAR" "$URL"
fi
echo "$SHA1  $JAR" | sha1sum -c --quiet

javac -proc:none -cp "$JAR" RenderGephi.java

RUN=(java -cp "$JAR:.")
if [ -z "${DISPLAY:-}" ] && [ "$(uname)" = "Linux" ]; then RUN=(xvfb-run -a "${RUN[@]}"); fi

mkdir -p ../../relatorio/figuras
for g in discussoes issues revisao consolidado; do
  tamanho=pagerank
  [ "$g" = issues ] && tamanho=pagerank_transposto
  "${RUN[@]}" RenderGephi "../scikit-learn/$g/grafo.gexf" "../../relatorio/figuras/$g.png" "$tamanho" \
    2>&1 | grep -E " -> |Exception" || true
done
