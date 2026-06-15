#!/usr/bin/env python3
"""Print a compact inventory of a research code repository."""

from __future__ import annotations

import argparse
from collections import Counter
from pathlib import Path


IGNORE_DIRS = {
    ".git",
    ".skill-init-tmp",
    ".hg",
    ".svn",
    "__pycache__",
    ".mypy_cache",
    ".pytest_cache",
    ".ruff_cache",
    ".tox",
    ".venv",
    "venv",
    "env",
    "node_modules",
    "dist",
    "build",
    "site-packages",
    "wandb",
    "runs",
    "outputs",
    "checkpoints",
    "data",
    "datasets",
}

ENTRY_NAMES = {
    "train.py",
    "main.py",
    "run.py",
    "eval.py",
    "evaluate.py",
    "inference.py",
    "predict.py",
    "demo.py",
    "app.py",
    "cli.py",
}

CONFIG_SUFFIXES = {".yaml", ".yml", ".json", ".toml", ".ini", ".cfg"}
README_NAMES = {"readme.md", "readme.rst", "readme.txt"}


def iter_files(root: Path, max_depth: int | None):
    root = root.resolve()
    for path in sorted(root.rglob("*")):
        rel = path.relative_to(root)
        if any(part in IGNORE_DIRS for part in rel.parts):
            continue
        if max_depth is not None and len(rel.parts) > max_depth:
            continue
        if path.is_file():
            yield path, rel


def classify(rel: Path) -> str | None:
    name = rel.name.lower()
    parts = {part.lower() for part in rel.parts}
    suffix = rel.suffix.lower()
    if name in README_NAMES:
        return "README"
    if rel.name in ENTRY_NAMES:
        return "entrypoint"
    if "config" in parts or "configs" in parts or suffix in CONFIG_SUFFIXES:
        return "config"
    if "src" in parts:
        return "src"
    if "scripts" in parts:
        return "script"
    if "docs" in parts or "doc" in parts:
        return "docs"
    if "examples" in parts or "example" in parts:
        return "example"
    if suffix == ".ipynb":
        return "notebook"
    return None


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", nargs="?", default=".", help="Repository path")
    parser.add_argument("--max-depth", type=int, default=3, help="Maximum relative file depth")
    parser.add_argument("--limit", type=int, default=200, help="Maximum highlighted files to print")
    args = parser.parse_args()

    root = Path(args.repo).resolve()
    if not root.is_dir():
        parser.error(f"not a directory: {root}")

    files = list(iter_files(root, args.max_depth))
    suffix_counts = Counter((rel.suffix.lower() or "<no_ext>") for _, rel in files)
    categories: dict[str, list[Path]] = {}
    for _, rel in files:
        category = classify(rel)
        if category:
            categories.setdefault(category, []).append(rel)

    print(f"# Repository inventory: {root}")
    print(f"\nFiles scanned: {len(files)}")

    print("\n## Extension counts")
    for suffix, count in suffix_counts.most_common(20):
        print(f"- {suffix}: {count}")

    print("\n## Highlighted paths")
    shown = 0
    for category in ["README", "entrypoint", "config", "src", "script", "docs", "example", "notebook"]:
        paths = categories.get(category, [])
        if not paths:
            continue
        print(f"\n### {category}")
        for rel in paths[: args.limit]:
            print(f"- {rel.as_posix()}")
            shown += 1
            if shown >= args.limit:
                print("- ...")
                return 0

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
