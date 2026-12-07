"""Which Python ideas a file uses, and the notebook that explains each one.

The file is read with ast, Python's own parser, so nothing in it runs.
"""

from __future__ import annotations

import ast
from collections import defaultdict
from collections.abc import Iterator
from dataclasses import dataclass

# An import points at a notebook. The longest matching dotted prefix wins, so http.server
# counts as a web API and http.client as an HTTP request.
MODULES = {
    "argparse": "cli",
    "asyncio": "async",
    "click": "cli",
    "contextlib": "context-managers",
    "csv": "csv",
    "dataclasses": "dataclasses",
    "datetime": "dates",
    "enum": "enums",
    "fastapi": "web-api",
    "flask": "web-api",
    "functools": "decorators",
    "http.client": "http-requests",
    "http.server": "web-api",
    "httpx": "http-requests",
    "importlib": "modules",
    "itertools": "generators",
    "json": "json",
    "logging": "logging",
    "pathlib": "files",
    "pyproj": "crs",
    "pytest": "testing",
    "re": "regex",
    "requests": "http-requests",
    "rich": "terminal",
    "shapely": "geometry",
    "sqlite3": "sqlite",
    "subprocess": "subprocesses",
    "textual": "terminal",
    "tkinter": "terminal",
    "tomllib": "pyproject",
    "typer": "cli",
    "typing": "type-hints",
    "unittest": "testing",
    "urllib": "http-requests",
    "venv": "environments",
    "zoneinfo": "dates",
}
ENUM_BASES = frozenset({"Enum", "StrEnum", "IntEnum", "Flag", "IntFlag"})
CLASS_DECORATORS = frozenset({"property", "staticmethod", "classmethod"})
FUNCTIONS = (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda)

# Every concept the scanner can name; a content test checks each is a notebook.
ALL_CONCEPTS = frozenset(
    {
        *MODULES.values(),
        "async",
        "classes",
        "closures",
        "comprehensions",
        "context-managers",
        "dataclasses",
        "decorators",
        "dicts",
        "enums",
        "errors",
        "files",
        "functions",
        "generators",
        "lists",
        "loops",
        "modules",
        "strings",
        "tuples-sets",
        "type-hints",
    }
)


@dataclass(frozen=True)
class Use:
    """One concept and the lines that use it."""

    concept: str
    lines: tuple[int, ...]


def module_concept(name: str) -> str | None:
    """The notebook for an imported module, by its longest known dotted prefix."""
    parts = name.split(".")
    for end in range(len(parts), 0, -1):
        concept = MODULES.get(".".join(parts[:end]))
        if concept:
            return concept
    return None


def _name(node: ast.expr) -> str:
    """The plain name of a decorator or base class: dataclass, functools.cache, Enum."""
    if isinstance(node, ast.Call):
        node = node.func
    if isinstance(node, ast.Attribute):
        return node.attr
    return node.id if isinstance(node, ast.Name) else ""


def _is_main_check(node: ast.If) -> bool:
    test = node.test
    return (
        isinstance(test, ast.Compare)
        and isinstance(test.left, ast.Name)
        and test.left.id == "__name__"
        and len(test.comparators) == 1
        and isinstance(test.comparators[0], ast.Constant)
        and test.comparators[0].value == "__main__"
    )


def _concepts(node: ast.AST) -> Iterator[str]:
    """The concepts one node of the tree shows."""
    if isinstance(node, ast.Import):
        yield "modules"
        for alias in node.names:
            if concept := module_concept(alias.name):
                yield concept
    elif isinstance(node, ast.ImportFrom):
        yield "modules"
        if node.module and (concept := module_concept(node.module)):
            yield concept
    elif isinstance(node, ast.If):
        yield "modules" if _is_main_check(node) else "loops"
    elif isinstance(node, FUNCTIONS):
        yield "functions"
        if isinstance(node, ast.AsyncFunctionDef):
            yield "async"
        if not isinstance(node, ast.Lambda):
            arguments = [*node.args.posonlyargs, *node.args.args, *node.args.kwonlyargs]
            if node.returns or any(argument.annotation for argument in arguments):
                yield "type-hints"
    elif isinstance(node, ast.ClassDef):
        yield "classes"
        if any(_name(base) in ENUM_BASES for base in node.bases):
            yield "enums"
    elif isinstance(node, (ast.Try, ast.TryStar, ast.Raise)):
        yield "errors"
    elif isinstance(node, (ast.With, ast.AsyncWith)):
        yield "context-managers"
        if isinstance(node, ast.AsyncWith):
            yield "async"
    elif isinstance(node, (ast.Yield, ast.YieldFrom)):
        yield "generators"
    elif isinstance(node, (ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp)):
        yield "comprehensions"
    elif isinstance(node, (ast.Await, ast.AsyncFor)):
        yield "async"
    elif isinstance(node, (ast.For, ast.While)):
        yield "loops"
    elif isinstance(node, ast.Dict):
        yield "dicts"
    elif isinstance(node, ast.List):
        yield "lists"
    elif isinstance(node, ast.Subscript) and isinstance(node.slice, ast.Slice):
        yield "lists"
    elif isinstance(node, ast.Set) or (
        isinstance(node, ast.Tuple) and isinstance(node.ctx, ast.Store)
    ):
        yield "tuples-sets"
    elif isinstance(node, ast.JoinedStr):
        yield "strings"
    elif isinstance(node, ast.AnnAssign):
        yield "type-hints"
    elif isinstance(node, ast.Nonlocal):
        yield "closures"
    elif isinstance(node, ast.Match):
        yield "enums"
    elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "open":
        yield "files"


def _decorators(tree: ast.AST) -> Iterator[tuple[str, int]]:
    """Each decorator's concept and its own line: @dataclass is a dataclass, @property part
    of a class, and anything else a decorator."""
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            for decorator in node.decorator_list:
                name = _name(decorator)
                if name == "dataclass":
                    yield "dataclasses", decorator.lineno
                elif name in CLASS_DECORATORS:
                    yield "classes", decorator.lineno
                else:
                    yield "decorators", decorator.lineno


def _nested_functions(tree: ast.AST) -> Iterator[int]:
    """The lines of functions defined inside other functions: closures."""
    for outer in ast.walk(tree):
        if isinstance(outer, FUNCTIONS):
            for inner in ast.walk(outer):
                if inner is not outer and isinstance(inner, FUNCTIONS):
                    yield inner.lineno


def scan(source: str) -> list[Use]:
    """The concepts some Python source uses, in the order they first appear.

    Raises SyntaxError when the source is not valid Python.
    """
    tree = ast.parse(source)
    found: dict[str, set[int]] = defaultdict(set)
    for node in ast.walk(tree):
        line = getattr(node, "lineno", None)
        if line is not None:
            for concept in _concepts(node):
                found[concept].add(line)
    for concept, line in _decorators(tree):
        found[concept].add(line)
    for line in _nested_functions(tree):
        found["closures"].add(line)
    uses = [Use(concept, tuple(sorted(lines))) for concept, lines in found.items()]
    return sorted(uses, key=lambda use: (use.lines[0], use.concept))
