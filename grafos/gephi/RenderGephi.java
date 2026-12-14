/*
 * Gera as figuras do relatório com o Gephi Toolkit (o Gephi sem interface gráfica).
 *
 * Para cada grafo.gexf: remove vértices isolados, aplica ForceAtlas2, define
 * tamanho = PageRank e cor = comunidade (atributos gravados pela grafolib) e
 * exporta um PNG pelo mesmo renderizador da aba Preview do Gephi.
 *
 * Os grafos e os algoritmos de análise continuam sendo os nossos: o Gephi só
 * faz o LAYOUT e o DESENHO, que é o uso permitido pelo enunciado.
 *
 * Uso (ver gerar_figuras.sh):
 *   xvfb-run -a java -cp lib/gephi-toolkit-0.10.1-all.jar:. RenderGephi entrada.gexf saida.png [atributo_tamanho]
 *   atributo_tamanho: pagerank (padrão) ou pagerank_transposto (usado no grafo de issues,
 *   em que o interessante é quem FECHA as issues, e não quem as teve fechadas)
 */
import java.awt.Color;
import java.awt.Font;
import java.io.File;
import java.util.*;

import org.gephi.graph.api.*;
import org.gephi.io.exporter.api.ExportController;
import org.gephi.io.exporter.preview.PNGExporter;
import org.gephi.io.importer.api.Container;
import org.gephi.io.importer.api.EdgeDirectionDefault;
import org.gephi.io.importer.api.ImportController;
import org.gephi.io.processor.plugin.DefaultProcessor;
import org.gephi.layout.plugin.forceAtlas2.ForceAtlas2;
import org.gephi.layout.plugin.forceAtlas2.ForceAtlas2Builder;
import org.gephi.preview.api.PreviewController;
import org.gephi.preview.api.PreviewProperties;
import org.gephi.preview.api.PreviewProperty;
import org.gephi.preview.types.EdgeColor;
import org.gephi.project.api.ProjectController;
import org.gephi.project.api.Workspace;
import org.openide.util.Lookup;

public class RenderGephi {

    // Paleta categórica em ordem fixa; comunidades além da 8ª ficam cinza.
    static final Color[] CORES = {
        new Color(0x257de0), new Color(0xf47230), new Color(0x00b894), new Color(0xf2a600),
        new Color(0xee7fac), new Color(0x008a17), new Color(0x6a4ce2), new Color(0xec4647)};
    static final Color CINZA = new Color(0xb8b8b8);
    static final int ROTULOS = 12;       // quantos logins (maior PageRank) aparecem
    static final long SEMENTE = 42;      // posições iniciais reproduzíveis

    static Column coluna(Table t, String titulo) {
        for (Column c : t) if (titulo.equals(c.getTitle()) || titulo.equals(c.getId())) return c;
        throw new IllegalArgumentException("atributo ausente no GEXF: " + titulo);
    }

    static String extensao(List<Node> nos) {
        float x0 = Float.MAX_VALUE, x1 = -Float.MAX_VALUE, s0 = Float.MAX_VALUE, s1 = 0;
        for (Node n : nos) { x0 = Math.min(x0, n.x()); x1 = Math.max(x1, n.x()); s0 = Math.min(s0, n.size()); s1 = Math.max(s1, n.size()); }
        return String.format("x em [%.0f, %.0f], tamanho em [%.1f, %.1f]", x0, x1, s0, s1);
    }

    static void normalizar(List<Node> nos, float largura) {
        float x0 = Float.MAX_VALUE, x1 = -Float.MAX_VALUE, y0 = Float.MAX_VALUE, y1 = -Float.MAX_VALUE;
        for (Node n : nos) { x0 = Math.min(x0, n.x()); x1 = Math.max(x1, n.x()); y0 = Math.min(y0, n.y()); y1 = Math.max(y1, n.y()); }
        float k = largura / Math.max(Math.max(x1 - x0, y1 - y0), 1e-3f);
        for (Node n : nos) { n.setX((n.x() - (x0 + x1) / 2) * k); n.setY((n.y() - (y0 + y1) / 2) * k); }
    }

    static double num(Object o) { return o == null ? 0.0 : ((Number) o).doubleValue(); }

    public static void main(String[] args) throws Exception {
        File entrada = new File(args[0]), saida = new File(args[1]);
        String attrTamanho = args.length > 2 ? args[2] : "pagerank";

        ProjectController pc = Lookup.getDefault().lookup(ProjectController.class);
        pc.newProject();
        Workspace ws = pc.getCurrentWorkspace();
        ImportController ic = Lookup.getDefault().lookup(ImportController.class);
        Container cont = ic.importFile(entrada);
        cont.getLoader().setEdgeDefault(EdgeDirectionDefault.DIRECTED);
        ic.process(cont, new DefaultProcessor(), ws);
        GraphModel gm = Lookup.getDefault().lookup(GraphController.class).getGraphModel(ws);
        DirectedGraph g = gm.getDirectedGraph();

        // 1) vértices isolados (o mapa de usuários é global aos quatro grafos)
        List<Node> isolados = new ArrayList<>();
        for (Node n : g.getNodes()) if (g.getDegree(n) == 0) isolados.add(n);
        g.removeAllNodes(isolados);

        // 2) tamanho = PageRank (escala linear, como o "Ranking" do Gephi), cor = comunidade
        Column prCol = coluna(gm.getNodeTable(), attrTamanho);
        Column comCol = coluna(gm.getNodeTable(), "comunidade");
        List<Node> nos = new ArrayList<>(Arrays.asList(g.getNodes().toArray()));
        nos.sort(Comparator.comparing(n -> (String) n.getId()));
        double prMin = Double.MAX_VALUE, prMax = -Double.MAX_VALUE;
        Map<Integer, Integer> tamCom = new HashMap<>();
        for (Node n : nos) {
            double p = num(n.getAttribute(prCol));
            prMin = Math.min(prMin, p); prMax = Math.max(prMax, p);
            tamCom.merge((int) num(n.getAttribute(comCol)), 1, Integer::sum);
        }
        List<Integer> ordemCom = new ArrayList<>(tamCom.keySet());
        ordemCom.sort((a, b) -> tamCom.get(b) - tamCom.get(a) != 0 ? tamCom.get(b) - tamCom.get(a) : a - b);
        Map<Integer, Color> corCom = new HashMap<>();
        for (int i = 0; i < ordemCom.size(); i++) corCom.put(ordemCom.get(i), i < CORES.length ? CORES[i] : CINZA);

        List<Node> porPr = new ArrayList<>(nos);
        porPr.sort((a, b) -> Double.compare(num(b.getAttribute(prCol)), num(a.getAttribute(prCol))));
        Set<Node> comRotulo = new HashSet<>(porPr.subList(0, Math.min(ROTULOS, porPr.size())));

        Random rnd = new Random(SEMENTE);
        for (Node n : nos) {
            double p = num(n.getAttribute(prCol));
            n.setSize((float) (4 + 36 * (prMax > prMin ? (p - prMin) / (prMax - prMin) : 0)));
            n.setColor(corCom.get((int) num(n.getAttribute(comCol))));
            n.setX((float) (rnd.nextDouble() * 1000 - 500));
            n.setY((float) (rnd.nextDouble() * 1000 - 500));
            if (!comRotulo.contains(n)) n.setLabel("");
        }

        // 3) ForceAtlas2: pesos normalizados e influência reduzida, senão os pesos altos
        //    (centenas) colapsam o núcleo num ponto; gravidade forte segura as folhas perto
        //    do núcleo (sem ela o desenho fica dezenas de vezes maior que os vértices).
        ForceAtlas2 fa = new ForceAtlas2Builder().buildLayout();
        fa.setGraphModel(gm);
        fa.resetPropertiesValues();
        fa.setThreadsCount(1);
        fa.setNormalizeEdgeWeights(true);
        fa.setEdgeWeightInfluence(0.5);
        fa.setLinLogMode(false);
        fa.setOutboundAttractionDistribution(false);
        fa.setScalingRatio(10.0);
        fa.setStrongGravityMode(true);  // segura as folhas perto do núcleo
        fa.setGravity(nos.size() > 800 ? 0.6 : 1.0);
        fa.setBarnesHutOptimize(true);
        fa.initAlgo();
        System.out.println("antes: " + extensao(nos) + " canAlgo=" + fa.canAlgo());
        for (int i = 0; i < 1500 && fa.canAlgo(); i++) fa.goAlgo();
        fa.setAdjustSizes(true);  // "Prevent Overlap" só no final, como recomendado
        for (int i = 0; i < 300 && fa.canAlgo(); i++) fa.goAlgo();
        fa.endAlgo();
        System.out.println("depois: " + extensao(nos));
        normalizar(nos, 1200f);  // desenho sempre com a mesma largura: tamanhos 4..40 ficam visíveis

        // 4) Preview: arestas finas e reescaladas, setas pequenas, rótulos só nos maiores
        PreviewController prev = Lookup.getDefault().lookup(PreviewController.class);
        PreviewProperties pp = prev.getModel(ws).getProperties();
        pp.putValue(PreviewProperty.BACKGROUND_COLOR, Color.WHITE);
        pp.putValue(PreviewProperty.EDGE_RESCALE_WEIGHT, true);
        pp.putValue(PreviewProperty.EDGE_RESCALE_WEIGHT_MIN, 0.15f);
        pp.putValue(PreviewProperty.EDGE_RESCALE_WEIGHT_MAX, 1.6f);
        pp.putValue(PreviewProperty.EDGE_THICKNESS, 1f);
        pp.putValue(PreviewProperty.EDGE_CURVED, false);
        pp.putValue(PreviewProperty.EDGE_OPACITY, 50f);
        pp.putValue(PreviewProperty.EDGE_COLOR, new EdgeColor(new Color(0x8a8a8a)));
        pp.putValue(PreviewProperty.ARROW_SIZE, 2f);
        pp.putValue(PreviewProperty.NODE_BORDER_WIDTH, 0.6f);
        pp.putValue(PreviewProperty.NODE_BORDER_COLOR, new org.gephi.preview.types.DependantColor(Color.WHITE));
        pp.putValue(PreviewProperty.SHOW_NODE_LABELS, true);
        pp.putValue(PreviewProperty.NODE_LABEL_PROPORTIONAL_SIZE, false);
        pp.putValue(PreviewProperty.NODE_LABEL_FONT, new Font(Font.SANS_SERIF, Font.BOLD, 30));
        pp.putValue(PreviewProperty.NODE_LABEL_COLOR, new org.gephi.preview.types.DependantOriginalColor(new Color(0x191919)));
        pp.putValue(PreviewProperty.NODE_LABEL_OUTLINE_SIZE, 6f);
        pp.putValue(PreviewProperty.NODE_LABEL_OUTLINE_COLOR, new org.gephi.preview.types.DependantColor(Color.WHITE));
        pp.putValue(PreviewProperty.NODE_LABEL_OUTLINE_OPACITY, 85f);
        prev.refreshPreview(ws);

        ExportController ec = Lookup.getDefault().lookup(ExportController.class);
        PNGExporter png = (PNGExporter) ec.getExporter("png");
        png.setWorkspace(ws);
        png.setWidth(2400);
        png.setHeight(2400);
        png.setMargin(4);
        png.setTransparentBackground(false);
        ec.exportFile(saida, png);
        System.out.printf("%s -> %s (%d vértices, %d arestas)%n", entrada, saida, g.getNodeCount(), g.getEdgeCount());
    }
}
