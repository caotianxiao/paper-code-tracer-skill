#!/usr/bin/env python3
"""Extract a lightweight Python class/function index from a repository."""

from __future__ import annotations

import argparse
import ast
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
}


def iter_python_files(root: Path):
    root = root.resolve()
    for path in sorted(root.rglob("*.py")):
        rel = path.relative_to(root)
        if any(part in IGNORE_DIRS for part in rel.parts):
            continue
        yield path, rel


def format_args(node: ast.arguments) -> str:
    args = [arg.arg for arg in node.posonlyargs + node.args]
    if node.vararg:
        args.append("*" + node.vararg.arg)
    args.extend(arg.arg for arg in node.kwonlyargs)
    if node.kwarg:
        args.append("**" + node.kwarg.arg)
    return ", ".join(args)


class SymbolVisitor(ast.NodeVisitor):
    def __init__(self):
        self.stack: list[str] = []
        self.rows: list[tuple[int, str, str, str]] = []

    def visit_ClassDef(self, node: ast.ClassDef) -> None:
        qualname = ".".join([*self.stack, node.name])
        self.rows.append((node.lineno, "class", qualname, ""))
        self.stack.append(node.name)
        self.generic_visit(node)
        self.stack.pop()

    def visit_FunctionDef(self, node: ast.FunctionDef) -> None:
        self._visit_function(node, "def")

    def visit_AsyncFunctionDef(self, node: ast.AsyncFunctionDef) -> None:
        self._visit_function(node, "async def")

    def _visit_function(self, node: ast.FunctionDef | ast.AsyncFunctionDef, kind: str) -> None:
        qualname = ".".join([*self.stack, node.name])
        self.rows.append((node.lineno, kind, qualname, format_args(node.args)))
        self.stack.append(node.name)
        self.generic_visit(node)
        self.stack.pop()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", nargs="?", default=".", help="Repository path")
    parser.add_argument("--include-private", action="store_true", help="Include symbols beginning with _")
    args = parser.parse_args()

    root = Path(args.repo).resolve()
    if not root.is_dir():
        parser.error(f"not a directory: {root}")

    print("| file | line | kind | symbol | args |")
    print("|---|---:|---|---|---|")
    for path, rel in iter_python_files(root):
        try:
            tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        except (SyntaxError, UnicodeDecodeError) as exc:
            print(f"| {rel.as_posix()} | - | error | {type(exc).__name__} | {str(exc).replace('|', '/')} |")
            continue

        visitor = SymbolVisitor()
        visitor.visit(tree)
        for line, kind, qualname, symbol_args in visitor.rows:
            if not args.include_private and qualname.split(".")[-1].startswith("_"):
                continue
            print(f"| {rel.as_posix()} | {line} | {kind} | `{qualname}` | `{symbol_args}` |")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
