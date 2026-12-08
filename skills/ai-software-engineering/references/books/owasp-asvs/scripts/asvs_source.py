"""Read section headings and requirement rows directly from the local ASVS Markdown."""

import re
from pathlib import Path

SOURCE = Path("references/source/ASVS")
VERSION = "5.0.0"
CONTROL_ROW = re.compile(
    r"\|\s*\*\*(\d+\.\d+\.\d+)\*\*\s*\|\s*(.*?)\s*\|\s*([123])\s*\|\s*"
)
CONTROL_QUERY = re.compile(
    r"(?<![\w.])(?:(?:v?(\d+\.\d+\.\d+)-|v))?(\d+\.\d+\.\d+)(?![\w.-])",
    re.IGNORECASE,
)


def section_paths(root):
    def order(path):
        return tuple(map(int, path.stem[1:].split(".")))

    return sorted((root / SOURCE).glob("V*.md"), key=order)


def source_controls(body):
    for number, line in enumerate(body.splitlines(), 1):
        if match := CONTROL_ROW.fullmatch(line):
            control, text, level = match.groups()
            yield control, number, text, int(level)


def query_controls(query):
    """Return version-aware references in query order."""
    return list(dict.fromkeys(CONTROL_QUERY.findall(query)))
