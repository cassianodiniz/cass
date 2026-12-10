#!/usr/bin/env python3
"""Resolve a media path in the private Google Drive library."""

import argparse
import os
import string
from pathlib import Path, PurePosixPath

ENV = "AI_SOFTWARE_ENGINEERING_DRIVE"
DRIVE_FOLDER = ("Estudo IA", "Ebooks Software AI")
MY_DRIVE = ("Meu Drive", "My Drive")


def find_drive_folders():
    configured = os.environ.get(ENV)
    if configured:
        return [Path(configured).expanduser()]
    home = Path.home()
    roots = [
        *sorted((home / "Library" / "CloudStorage").glob("GoogleDrive-*")),
        home / "Google Drive",
    ]
    if os.name == "nt":
        roots.extend(Path(f"{letter}:\\") for letter in string.ascii_uppercase)
    candidates = [base.joinpath(label, *DRIVE_FOLDER) for base in roots for label in MY_DRIVE]
    candidates.append((home / "Google Drive").joinpath(*DRIVE_FOLDER))
    return list(dict.fromkeys(folder.resolve() for folder in candidates if folder.is_dir()))


def resolve_media(relative, folders=None):
    logical = PurePosixPath(relative)
    if logical.is_absolute() or ".." in logical.parts or "\\" in relative or ":" in relative:
        raise ValueError("Informe o caminho relativo ao diretório Ebooks Software AI.")
    if len(logical.parts) == 1 and logical.suffix.lower() == ".pdf":
        pass
    elif (
        len(logical.parts) < 3
        or logical.parts[0] != "Imagens"
        or logical.suffix.lower() not in {".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg"}
    ):
        raise ValueError("Informe um PDF ou um caminho Imagens/<livro>/<arquivo>.")
    matches = set()
    for folder in find_drive_folders() if folders is None else folders:
        root = folder.resolve()
        candidate = root.joinpath(*logical.parts).resolve()
        if candidate.is_relative_to(root) and candidate.is_file():
            matches.add(candidate)
    if len(matches) > 1:
        raise ValueError(f"Há mais de uma biblioteca montada. Defina {ENV} para escolher.")
    return next(iter(matches), None)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("arquivo", help="Arquivo relativo a Ebooks Software AI")
    args = parser.parse_args()
    try:
        path = resolve_media(args.arquivo)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    if path is None:
        parser.exit(1, f"Arquivo indisponível no Drive local. Confira a sincronização ou {ENV}.\n")
    print(path)


if __name__ == "__main__":
    main()
