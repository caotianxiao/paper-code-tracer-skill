#!/usr/bin/env python3
"""Search repository text files for paper-method keywords and simple variants."""

from __future__ import annotations

import argparse
import re
from collections import defaultdict
from pathlib import Path


IGNORE_DIRS = {
    ".git",
    ".skill-init-tmp",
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
}

BINARY_SUFFIXES = {
    ".png",
    ".jpg",
    ".jpeg",
    ".gif",
    ".webp",
    ".pdf",
    ".zip",
    ".tar",
    ".gz",
    ".pt",
    ".pth",
    ".ckpt",
    ".onnx",
    ".npy",
    ".npz",
}


def snake_case(term: str) -> str:
    term = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", term)
    term = re.sub(r"[^A-Za-z0-9]+", "_", term)
    return term.strip("_").lower()


def variants(term: str) -> list[str]:
    cleaned = term.strip()
    if not cleaned:
        return []
    snake = snake_case(cleaned)
    kebab = snake.replace("_", "-")
    compact = snake.replace("_", "")
    lower = cleaned.lower()
    values = [cleaned, lower, snake, kebab, compact]
    return list(dict.fromkeys(value for value in values if value))


def load_terms(args: argparse.Namespace) -> list[str]:
    terms = list(args.terms or [])
    if args.terms_file:
        path = Path(args.terms_file)
        terms.extend(line.strip() for line in path.read_text(encoding="utf-8").splitlines())
    return [term for term in terms if term.strip()]


def iter_text_files(root: Path):
    root = root.resolve()
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(root)
        if any(part in IGNORE_DIRS for part in rel.parts):
            continue
        if path.suffix.lower() in BINARY_SUFFIXES:
            continue
        yield path, rel


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", nargs="?", default=".", help="Repository path")
    parser.add_argument("--terms", nargs="*", help="Search terms")
    parser.add_argument("--terms-file", help="UTF-8 file with one search term per line")
    parser.add_argument("--context", type=int, default=0, help="Reserved for future context output")
    parser.add_argument("--max-matches", type=int, default=200, help="Maximum matches to print")
    args = parser.parse_args()

    root = Path(args.repo).resolve()
    if not root.is_dir():
        parser.error(f"not a directory: {root}")

    terms = load_terms(args)
    if not terms:
        parser.error("provide --terms or --terms-file")

    variant_map = {term: variants(term) for term in terms}
    patterns = {
        term: re.compile("|".join(re.escape(value) for value in values), re.IGNORECASE)
        for term, values in variant_map.items()
        if values
    }

    matches: dict[str, list[tuple[str, int, str]]] = defaultdict(list)
    total = 0
    for path, rel in iter_text_files(root):
        try:
            lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
        except OSError:
            continue
        for line_no, line in enumerate(lines, start=1):
            for term, pattern in patterns.items():
                if pattern.search(line):
                    snippet = line.strip()
                    if len(snippet) > 180:
                        snippet = snippet[:177] + "..."
                    matches[term].append((rel.as_posix(), line_no, snippet))
                    total += 1
                    if total >= args.max_matches:
                        break
            if total >= args.max_matches:
                break
        if total >= args.max_matches:
            break

    for term in terms:
        values = ", ".join(variant_map.get(term, []))
        print(f"\n## {term}")
        print(f"variants: {values}")
        term_matches = matches.get(term, [])
        if not term_matches:
            print("- no matches")
            continue
        for rel, line_no, snippet in term_matches:
            print(f"- {rel}:{line_no}: {snippet}")

    if total >= args.max_matches:
        print(f"\nStopped after --max-matches={args.max_matches}.")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
