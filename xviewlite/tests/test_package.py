"""Checks that the package works when it is installed, not only from a checkout.

The first three read the source and need nothing but pytest. The last one starts
the application and is skipped when its dependencies are not installed.
"""

import ast
import os
from pathlib import Path

import pytest

PACKAGE = Path(__file__).resolve().parents[1]
SOURCES = sorted(
    p for p in PACKAGE.rglob("*.py")
    if "tests" not in p.relative_to(PACKAGE).parts and p.name not in ("scratch.py", "_version.py")
)
# Names that a script started from the package folder could import directly.
LOCAL_NAMES = {p.name for p in PACKAGE.iterdir() if p.is_dir() and not p.name.startswith(("_", "."))} | {
    p.stem for p in PACKAGE.glob("*.py")
}


def imports(path):
    tree = ast.parse(path.read_text(), filename=str(path))
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                yield alias.name
        elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
            yield node.module


def test_modules_are_imported_through_the_package():
    found = [
        f"{path.relative_to(PACKAGE)}: {name}"
        for path in SOURCES
        for name in imports(path)
        if name.split(".")[0] in LOCAL_NAMES
    ]
    assert not found, "import these as xviewlite.<name>:\n" + "\n".join(found)


def test_pkg_resources_is_not_used():
    found = [
        str(path.relative_to(PACKAGE))
        for path in SOURCES
        if "pkg_resources" in {name.split(".")[0] for name in imports(path)}
    ]
    assert not found, "use importlib.resources (xviewlite.resources.package_file) instead: " + ", ".join(found)


def package_file_arguments():
    for path in SOURCES:
        for node in ast.walk(ast.parse(path.read_text(), filename=str(path))):
            if (
                isinstance(node, ast.Call)
                and isinstance(node.func, ast.Name)
                and node.func.id == "package_file"
                and all(isinstance(a, ast.Constant) for a in node.args)
            ):
                yield tuple(a.value for a in node.args)


def test_files_that_the_code_asks_for_exist():
    from xviewlite.resources import package_file

    wanted = set(package_file_arguments())
    assert wanted, "no package_file() calls found"
    missing = [parts for parts in wanted if not os.path.isfile(package_file(*parts))]
    assert not missing, missing


def test_main_window_can_be_created(monkeypatch):
    pytest.importorskip("PyQt5")
    pytest.importorskip("xas")
    pytest.importorskip("pymatgen")
    monkeypatch.setenv("QT_QPA_PLATFORM", "offscreen")
    from PyQt5 import QtWidgets

    from xviewlite import xview

    app = QtWidgets.QApplication.instance() or QtWidgets.QApplication([])
    window = xview.XviewGui()
    assert window.widget_xfit is not None
    window.close()
    assert app is not None
