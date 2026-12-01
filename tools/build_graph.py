"""Build a node/edge graph from Obsidian [[wikilinks]] in this repo.

Usage: python3 tools/build_graph.py
Writes graph/graph.json and graph/graph.mmd.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LINK = re.compile(r"\[\[([^\]|#]+)(?:[#|][^\]]*)?\]\]")
SKIP = {"tools", "graph", ".git"}


def main() -> None:
    notes = {p.stem: p for p in ROOT.rglob("*.md")
             if not SKIP & set(p.relative_to(ROOT).parts) and p.name != "README.md"}
    edges = set()
    for name, path in notes.items():
        for target in LINK.findall(path.read_text(encoding="utf-8")):
            target = target.strip()
            if target in notes and target != name:
                edges.add(tuple(sorted((name, target))))
    nodes = [{"id": n, "group": notes[n].parent.name} for n in sorted(notes)]
    out = ROOT / "graph"
    out.mkdir(exist_ok=True)
    (out / "graph.json").write_text(json.dumps(
        {"nodes": nodes, "edges": [{"source": a, "target": b} for a, b in sorted(edges)]},
        indent=2), encoding="utf-8")
    ids = {n: f"n{i}" for i, n in enumerate(sorted(notes))}
    lines = ["graph LR"] + [f'  {ids[n]}["{n}"]' for n in sorted(notes)]
    lines += [f"  {ids[a]} --- {ids[b]}" for a, b in sorted(edges)]
    (out / "graph.mmd").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"{len(nodes)} nodes, {len(edges)} edges")


if __name__ == "__main__":
    main()
