---
tags: [how-to]
up: "[[Home]]"
status: educational template
---
# How to build the graph

1. Open this folder as a vault in Obsidian and press the Graph view button. Every `[[link]]` becomes an edge.
2. Or run `python3 tools/build_graph.py` from the repo root. It writes `graph/graph.json` (nodes and edges) and `graph/graph.mmd` (a Mermaid diagram GitHub renders).
3. To add a node: copy any note, change the title, keep the `up:` and `related:` lines, and link it from [[Home]].
4. Rule for every note: educational wording, no patient or staff data, no prices, no clinical claims.
