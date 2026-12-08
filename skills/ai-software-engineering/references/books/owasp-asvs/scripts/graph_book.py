"""Resolve Graphify relationships against sources indexed by the book search."""

from __future__ import annotations

import json
import re
from collections import Counter

from pathlib import Path, PurePosixPath

from build_search_index import fold


PAGE_MARKER = re.compile(r"<!--\s*PDF_PAGE:\s*(\d+)\s*-->", re.IGNORECASE)
PAGE_LOCATION = re.compile(r"\b(?:pp?\.|página)\s*(\d+)(?:\s*[-–—]\s*(\d+))?", re.IGNORECASE)
FIGURE = re.compile(r"\b(?:figura|tabela|figure|table)\s+(\d+-\d+)")


def empty_graph(status):
    return {"status": status, "anchors": [], "connections": [], "pages": []}


def reference_key(reference):
    return (reference["source_path"], reference["source_location"] if reference["page"] is None else "")


def graph_references(items, documents, chapter_sources):
    results = {}
    for item in items:
        for source in (item, *(item.get("support") or [])):
            raw = source.get("source_file")
            if not raw:
                continue
            path = PurePosixPath(raw.replace("\\", "/"))
            if not path.parts or path.is_absolute() or ".." in path.parts or ":" in path.parts[0]:
                continue
            location = source.get("source_location") or ""
            matches = [doc for doc in documents if doc["source_path"] == path.as_posix()]
            if not matches and len(path.parts) == 1:
                matches = [doc for doc in documents if PurePosixPath(doc["source_path"]).name == path.name]
            chapter_path = chapter_sources.get(path.as_posix())
            if not matches and chapter_path:
                chapter = re.match(r"ch\d+", chapter_path.name, re.IGNORECASE)
                chapter_name = chapter.group().lower() if chapter else chapter_path.stem
                ranges = [(int(first), int(last or first)) for first, last in PAGE_LOCATION.findall(location)]
                if not ranges and (line := re.match(r"^L(\d+)\b", location)):
                    lines = chapter_path.read_text(encoding="utf-8").splitlines()
                    number = int(line.group(1))
                    if 0 < number <= len(lines):
                        markers = PAGE_MARKER.findall("\n".join(lines[:number]))
                        if markers:
                            ranges = [(int(markers[-1]), int(markers[-1]))]
                matches = [
                    doc for doc in documents if doc["chapter"] == chapter_name and doc["page"] is not None
                    and any(first <= doc["page"] <= last for first, last in ranges)
                ]
            for doc in matches:
                reference = {**doc, "source_location": location}
                results.setdefault(reference_key(reference), reference)
    return list(results.values())


def graph_context(root: Path, query: str, detected: list[dict], connection, stopwords: set[str], controls: list[str]) -> dict:
    graph_path = root / "graphify-out" / "graph.json"
    payload = json.loads(graph_path.read_text(encoding="utf-8"))
    nodes = {node["id"]: node for node in payload["nodes"]}
    links = payload.get("links", payload.get("edges"))
    if not nodes or not isinstance(links, list):
        return empty_graph("unavailable")

    def words(value):
        return set(re.findall(r"[\w]+(?:-\d+)?", fold(value))) - stopwords

    query = re.sub(r"(?<=\d)[‐‑‒–—](?=\d)", "-", fold(query))
    phrases = {fold(topic["label"]) for topic in detected}
    query_words = words(query).union(*(words(phrase) for phrase in phrases))
    label_words = {key: words(node["label"]) for key, node in nodes.items()}
    frequency = Counter(word for tokens in label_words.values() for word in tokens)
    identifiers = set(FIGURE.findall(query))
    ranks = {}
    for key, node in nodes.items():
        if controls:
            if node.get("control_id") in controls:
                ranks[key] = (True, True, 1.0)
            continue
        label = fold(node["label"])
        overlap = query_words & label_words[key]
        figure_match = bool(identifiers.intersection(FIGURE.findall(label)))
        exact = label in phrases or bool(re.search(rf"(?<!\w){re.escape(label)}(?!\w)", query))
        if figure_match or overlap - {"figura", "tabela", "figure", "table"}:
            relevance = sum(frequency[word] ** -0.5 for word in sorted(overlap))
            ranks[key] = (figure_match, exact, relevance)

    seeds = sorted(ranks, key=ranks.get, reverse=True)[:4]
    if not seeds:
        return empty_graph("no_match")

    documents = [
        {"source_path": path, "page": page, "chapter": chapter}
        for path, page, chapter in connection.execute("SELECT source_path, page, chapter FROM documents ORDER BY ordinal")
        if (root / path).resolve().is_relative_to(root) and (root / path).is_file()
    ]
    chapters = (root / "references" / "chapters").glob("*-source.md")
    chapter_sources = {}
    for path in chapters:
        if path.resolve().is_relative_to(root):
            chapter_sources[path.name] = path
            chapter_sources[path.relative_to(root).as_posix()] = path

    priority = {key: rank for rank, key in enumerate(seeds)}
    nearby = [link for link in links if all(link.get(end) in nodes for end in ("source", "target"))
              and any(link[end] in priority for end in ("source", "target"))]

    def edge_order(link):
        a, b = (priority.get(link[end], len(seeds)) for end in ("source", "target"))
        return max(a, b), min(a, b)

    anchors = [{"label": nodes[key]["label"], "references": graph_references([nodes[key]], documents, chapter_sources)}
               for key in seeds]
    connections = []
    for link in sorted(nearby, key=edge_order):
        source, target = nodes[link["source"]], nodes[link["target"]]
        references = graph_references([link, source, target], documents, chapter_sources)
        if references:
            connections.append({"source": source["label"], "target": target["label"],
                                "relation": link.get("relation"), "confidence": link.get("confidence"),
                                "references": references})
        if len(connections) == 6:
            break

    pages = {reference_key(ref): ref for item in [*anchors, *connections] for ref in item["references"]}
    return {"status": "ok" if pages else "no_match", "anchors": anchors,
            "connections": connections, "pages": list(pages.values())}
