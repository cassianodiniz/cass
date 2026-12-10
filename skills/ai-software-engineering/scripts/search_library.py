#!/usr/bin/env python3
"""Locate candidates across development books without conflating their evidence."""

import argparse
import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from localizar_midia import find_drive_folders, resolve_media


LIBRARY = Path(__file__).resolve().parents[1]
CATALOG = LIBRARY / 'references' / 'library.json'


def describe(entry, drive_folders):
    root = (LIBRARY / entry['root']).resolve()
    if not root.is_relative_to(LIBRARY):
        raise ValueError(f"Fonte fora da biblioteca: {entry['id']}")
    guide = trusted_path(root, entry['guide'])
    index = trusted_path(root, entry['index'])
    runtime = trusted_path(root, 'scripts/search_book.py')
    pdf = trusted_path(root, entry.get('pdf_rel', f'references/source/{entry["id"]}-pt-br.pdf'))
    if pdf is None and entry.get('drive_pdf'):
        pdf = resolve_media(entry['drive_pdf'], drive_folders)
    return {
        **entry,
        'guide': str(guide) if guide else None,
        'index': str(index) if index else None,
        'pdf': str(pdf) if pdf else None,
        'sqlite': trusted_path(root, 'references/search/book-search.sqlite3') is not None,
        'graphify': trusted_path(root, 'graphify-out/graph.json') is not None,
        'searchable': guide is not None and runtime is not None,
    }


def trusted_path(root, value):
    if not value:
        return None
    path = (root / value).resolve()
    return path if path.is_relative_to(root) and path.is_file() else None


def local_references(root, references):
    return [
        {**reference, 'source_path': str(path)}
        for reference in references
        if (path := trusted_path(root, reference.get('source_path')))
    ]


def combine(entry, queries, limit):
    if not entry['searchable']:
        return {**entry, 'status': 'pdf_only' if entry['pdf'] or entry.get('drive_pdf_url') else 'unavailable', 'results': []}

    root = (LIBRARY / entry['root']).resolve()
    hits = {}
    graphs = []
    errors = []
    for query in queries:
        command = [sys.executable, str(root / 'scripts/search_book.py'), '--json',
                   '--comprehensive', '--limit', str(limit)]
        if entry['graphify']:
            command.append('--graph')
        try:
            run = subprocess.run([*command, '--', query], cwd=root, capture_output=True,
                                 text=True, encoding='utf-8', timeout=45)
            result = json.loads(run.stdout)
            if run.returncode not in (0, 1) or result.get('source_scope') != 'book-only':
                raise ValueError('unexpected book search result')
        except (OSError, ValueError, subprocess.TimeoutExpired) as exc:
            errors.append({'query': query, 'error': str(exc)})
            continue

        if 'graph' in result:
            graph = result['graph']
            connections = []
            for connection in graph.get('connections', []):
                references = local_references(root, connection.get('references', []))
                if references:
                    connections.append({**connection, 'references': references})
            pages = local_references(root, graph.get('pages', []))
            graphs.append({'query': query, 'status': graph.get('status') if pages else 'no_match',
                           'connections': connections[:3], 'pages': pages[:limit]})
        for hit in result.get('results', []):
            source = trusted_path(root, hit.get('source_path'))
            if source:
                known = hits.setdefault(source, {**hit, 'source_path': str(source), 'matched_queries': []})
                known['matched_queries'].append(query)

    status = 'ok' if hits else 'no_match'
    if not hits and any(graph['status'] == 'ok' for graph in graphs):
        status = 'graph_candidates'
    if len(errors) == len(queries):
        status = 'search_error'
    selected = sorted(hits.values(), key=lambda hit: len(hit['matched_queries']), reverse=True)[:limit]
    return {**entry, 'status': status, 'results': selected, 'graph': graphs, 'errors': errors}


def main():
    catalog = json.loads(CATALOG.read_text(encoding='utf-8'))
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('query', nargs='?')
    parser.add_argument('--variant', action='append', default=[])
    parser.add_argument('--source', action='append', choices=[entry['id'] for entry in catalog])
    parser.add_argument('--limit', type=int, choices=range(1, 11), default=3)
    parser.add_argument('--list', action='store_true')
    args = parser.parse_args()
    try:
        drive_folders = find_drive_folders()
        entries = [describe(entry, drive_folders) for entry in catalog
                   if not args.source or entry['id'] in args.source]
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    if args.list:
        print(json.dumps(entries, ensure_ascii=False, indent=2))
        return
    if not args.query or not args.query.strip():
        parser.error('supply a query or use --list')
    queries = list(dict.fromkeys(q.strip() for q in [args.query, *args.variant] if q.strip()))
    with ThreadPoolExecutor(max_workers=min(4, len(entries))) as executor:
        results = list(executor.map(lambda entry: combine(entry, queries, args.limit), entries))
    print(json.dumps({'queries': queries, 'sources': results}, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
