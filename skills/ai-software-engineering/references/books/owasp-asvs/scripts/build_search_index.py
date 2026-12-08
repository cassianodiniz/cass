#!/usr/bin/env python3
"""Index the original ASVS Markdown and requirement rows in SQLite FTS5."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sqlite3
import sys
import tempfile
import unicodedata
from pathlib import Path

from asvs_source import section_paths, source_controls


def fold(value: str) -> str:
    value = unicodedata.normalize("NFKD", value)
    value = "".join(char for char in value if not unicodedata.combining(char))
    return re.sub(r"\s+", " ", value.casefold()).strip()


def load_json(path: Path, default: object) -> object:
    if not path.is_file():
        return default
    return json.loads(path.read_text(encoding="utf-8"))


def load_topics(root: Path) -> list[dict]:
    path = root / "references" / "search" / "topic-aliases.json"
    payload = load_json(path, {"topics": []})
    topics = payload.get("topics", []) if isinstance(payload, dict) else []
    normalized = []
    for raw in topics:
        canonical = str(raw.get("canonical", "")).strip()
        label = str(raw.get("label", canonical)).strip()
        home = str(raw.get("home_chapter", "")).strip()
        aliases = []
        for value in raw.get("aliases", []):
            alias = str(value).strip()
            if alias and len(fold(alias)) >= 2:
                aliases.append(alias)
        aliases = list(dict.fromkeys(aliases))
        if canonical and aliases:
            normalized.append(
                {
                    "canonical": canonical,
                    "label": label or canonical,
                    "home_chapter": home,
                    "aliases": aliases,
                }
            )
    return normalized


def discover_documents(root: Path) -> list[dict]:
    return [
        {"kind": "section", "ordinal": ordinal, "page": None,
         "chapter": path.stem.split(".")[0], "path": path}
        for ordinal, path in enumerate(section_paths(root), 1)
    ]


def source_fingerprint(root: Path) -> str:
    digest = hashlib.sha256(b"asvs-native-v1\0")
    documents = discover_documents(root)
    for document in documents:
        path = document["path"]
        digest.update(path.relative_to(root).as_posix().encode("utf-8"))
        digest.update(path.read_bytes())
    aliases = root / "references" / "search" / "topic-aliases.json"
    if aliases.is_file():
        digest.update(aliases.name.encode("utf-8"))
        digest.update(aliases.read_bytes())
    return digest.hexdigest()


def contains_alias(folded_body: str, folded_alias: str) -> bool:
    return bool(re.search(rf"(?<!\w){re.escape(folded_alias)}(?!\w)", folded_body))


def build(root: Path, output: Path) -> dict:
    root = root.resolve()
    documents = discover_documents(root)
    if not documents:
        raise ValueError("No ASVS Markdown sections found in references/source/ASVS.")
    topics = load_topics(root)
    fingerprint = source_fingerprint(root)
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=output.parent, prefix=output.name, delete=False) as handle:
        temporary = Path(handle.name)
    connection = sqlite3.connect(str(temporary))
    try:
        connection.executescript(
            """
            PRAGMA journal_mode=OFF;
            PRAGMA synchronous=OFF;
            CREATE TABLE metadata(key TEXT PRIMARY KEY, value TEXT NOT NULL);
            CREATE TABLE documents(
                id INTEGER PRIMARY KEY,
                document_kind TEXT NOT NULL,
                ordinal INTEGER NOT NULL,
                page INTEGER,
                chapter TEXT NOT NULL,
                source_path TEXT NOT NULL UNIQUE,
                body TEXT NOT NULL,
                folded_body TEXT NOT NULL
            );
            CREATE VIRTUAL TABLE documents_fts USING fts5(
                body,
                content='documents',
                content_rowid='id',
                tokenize='unicode61 remove_diacritics 2'
            );
            CREATE TABLE topic_aliases(
                canonical TEXT NOT NULL,
                label TEXT NOT NULL,
                home_chapter TEXT NOT NULL,
                alias TEXT NOT NULL,
                folded_alias TEXT NOT NULL,
                PRIMARY KEY(canonical, folded_alias)
            );
            CREATE TABLE mentions(
                canonical TEXT NOT NULL,
                document_id INTEGER NOT NULL,
                alias TEXT NOT NULL,
                PRIMARY KEY(canonical, document_id, alias),
                FOREIGN KEY(document_id) REFERENCES documents(id)
            );
            CREATE INDEX mentions_topic_document ON mentions(canonical, document_id);
            CREATE TABLE controls(
                control TEXT PRIMARY KEY,
                document_id INTEGER NOT NULL REFERENCES documents(id),
                line INTEGER NOT NULL,
                description TEXT NOT NULL,
                level INTEGER NOT NULL CHECK(level BETWEEN 1 AND 3)
            );
            CREATE INDEX controls_document ON controls(document_id);
            """
        )
        connection.execute("INSERT INTO metadata VALUES (?, ?)", ("schema_version", "1"))
        connection.execute("INSERT INTO metadata VALUES (?, ?)", ("fingerprint", fingerprint))

        normalized_topics = []
        for topic in topics:
            aliases = [(alias, fold(alias)) for alias in topic["aliases"]]
            normalized_topics.append((topic, aliases))
            for alias, folded_alias in aliases:
                connection.execute(
                    "INSERT INTO topic_aliases VALUES (?, ?, ?, ?, ?)",
                    (
                        topic["canonical"],
                        topic["label"],
                        topic["home_chapter"],
                        alias,
                        folded_alias,
                    ),
                )

        mention_count = 0
        for document in documents:
            path = document["path"]
            body = path.read_text(encoding="utf-8")
            folded_body = fold(body)
            cursor = connection.execute(
                """INSERT INTO documents
                   (document_kind, ordinal, page, chapter, source_path, body, folded_body)
                   VALUES (?, ?, ?, ?, ?, ?, ?)""",
                (
                    document["kind"],
                    document["ordinal"],
                    document["page"],
                    document["chapter"],
                    path.relative_to(root).as_posix(),
                    body,
                    folded_body,
                ),
            )
            document_id = cursor.lastrowid
            connection.executemany(
                "INSERT INTO controls VALUES (?, ?, ?, ?, ?)",
                ((control, document_id, line, text, level)
                 for control, line, text, level in source_controls(body)),
            )
            for topic, aliases in normalized_topics:
                for alias, folded_alias in aliases:
                    if contains_alias(folded_body, folded_alias):
                        connection.execute(
                            "INSERT OR IGNORE INTO mentions VALUES (?, ?, ?)",
                            (topic["canonical"], document_id, alias),
                        )
                        mention_count += 1
        connection.execute("INSERT INTO documents_fts(documents_fts) VALUES ('rebuild')")
        control_count = connection.execute("SELECT COUNT(*) FROM controls").fetchone()[0]
        connection.commit()
    except sqlite3.OperationalError as exc:
        if "fts5" in str(exc).casefold():
            raise RuntimeError("This Python SQLite build does not include FTS5") from exc
        raise
    finally:
        connection.close()
        if sys.exc_info()[0] is not None:
            temporary.unlink(missing_ok=True)
    try:
        temporary.replace(output)
    finally:
        temporary.unlink(missing_ok=True)
    return {
        "documents": len(documents),
        "mentions": mention_count,
        "controls": control_count,
        "fts5_enabled": True,
        "fingerprint": fingerprint,
        "database": output.relative_to(root).as_posix(),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    root = args.root.resolve()
    output = args.output or root / "references" / "search" / "book-search.sqlite3"
    print(json.dumps(build(root, output), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
