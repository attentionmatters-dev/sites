"""A Python package as the pictures see it: its modules, imports and named hosts.

Reads the source only, runs none of it (docs/pictures.md).
"""

from __future__ import annotations

import ast
import re
from collections.abc import Iterator
from pathlib import Path

HOST = re.compile(r"https://([A-Za-z0-9.{}\-]+\.[a-z]{2,})(?=[/:])")


class Package:
    """The modules of a Python package, what they import and which hosts they name."""

    def __init__(self, root: Path, name: str) -> None:
        self.name = name
        self.files: dict[str, Path] = {}
        for path in sorted((root / name).rglob("*.py")):
            module = ".".join(path.relative_to(root).with_suffix("").parts)
            self.files[module.removesuffix(".__init__")] = path
        self.trees = {m: ast.parse(p.read_text("utf-8")) for m, p in self.files.items()}

    def _base(self, module: str, node: ast.ImportFrom) -> str:
        """The package an import starts from; ``from .x`` counts from the module's package."""
        if not node.level:
            return node.module or ""
        is_package = self.files[module].name == "__init__.py"
        here = module.split(".") if is_package else module.split(".")[:-1]
        parts = here[: len(here) - node.level + 1]
        return ".".join([*parts, node.module] if node.module else parts)

    def imports(self, module: str) -> set[str]:
        names: set[str] = set()
        for node in ast.walk(self.trees[module]):
            if isinstance(node, ast.Import):
                names |= {a.name for a in node.names}
            elif isinstance(node, ast.ImportFrom):
                base = self._base(module, node)
                names |= {base} | {f"{base}.{a.name}" for a in node.names}
        return names & set(self.files)

    def reachable(self, module: str) -> set[str]:
        seen: set[str] = set()
        todo = [module]
        while todo:
            current = todo.pop()
            if current not in seen:
                seen.add(current)
                todo += self.imports(current)
        return seen

    def strings(self, module: str) -> Iterator[str]:
        """The strings of a module without its docstrings."""
        tree = self.trees[module]
        docs = {id(n.value) for n in ast.walk(tree) if isinstance(n, ast.Expr)}
        for node in ast.walk(tree):
            if isinstance(node, ast.Constant) and isinstance(node.value, str):
                if id(node) not in docs:
                    yield node.value

    def hosts(self) -> dict[str, set[str]]:
        """Hosts in the strings of the code, with the modules that name them."""
        found: dict[str, set[str]] = {}
        for module in self.trees:
            if "demo" in module.rpartition(".")[2]:
                continue
            for text in self.strings(module):
                for host in HOST.findall(text.replace("\\", "")):
                    found.setdefault(host, set()).add(module)
        return found
