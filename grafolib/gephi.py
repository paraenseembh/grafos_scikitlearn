"""Escritor GEXF 1.3 compartilhado pelas duas representações.

Usa apenas a interface pública de AbstractGraph (getEdges, rótulos, pesos),
portanto funciona igual para matriz e lista.
"""

from __future__ import annotations

import xml.etree.ElementTree as ET
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .abstract_graph import AbstractGraph

GEXF_NS = "http://gexf.net/1.3"


def _attr_type(values: list) -> str:
    if all(isinstance(x, bool) for x in values):
        return "boolean"
    if all(isinstance(x, int) and not isinstance(x, bool) for x in values):
        return "integer"
    if all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in values):
        return "double"
    return "string"


def write_gexf(graph: "AbstractGraph", path: str, vertex_attrs: dict[str, list]) -> None:
    n = graph.getVertexCount()
    for name, values in vertex_attrs.items():
        if len(values) != n:
            raise ValueError(f"atributo {name!r} tem {len(values)} valores, esperado {n}")

    root = ET.Element("gexf", {"xmlns": GEXF_NS, "version": "1.3"})
    meta = ET.SubElement(root, "meta")
    ET.SubElement(meta, "creator").text = "grafolib (TP Grafos PUC Minas)"
    g = ET.SubElement(root, "graph", {"defaultedgetype": "directed", "mode": "static"})

    attrs = ET.SubElement(g, "attributes", {"class": "node"})
    all_attrs = {"vertex_weight": [graph.getVertexWeight(v) for v in range(n)], **vertex_attrs}
    ids = {}
    for i, (name, values) in enumerate(all_attrs.items()):
        ids[name] = str(i)
        ET.SubElement(attrs, "attribute", {"id": str(i), "title": name, "type": _attr_type(values) if n else "double"})

    nodes = ET.SubElement(g, "nodes")
    for v in range(n):
        node = ET.SubElement(nodes, "node", {"id": str(v), "label": graph.getVertexLabel(v)})
        av = ET.SubElement(node, "attvalues")
        for name, values in all_attrs.items():
            ET.SubElement(av, "attvalue", {"for": ids[name], "value": str(values[v])})

    edges = ET.SubElement(g, "edges")
    for i, (u, v, w) in enumerate(graph.getEdges()):
        ET.SubElement(edges, "edge", {"id": str(i), "source": str(u), "target": str(v), "weight": repr(float(w))})

    tree = ET.ElementTree(root)
    ET.indent(tree)
    tree.write(path, encoding="utf-8", xml_declaration=True)
