"""Every module must import, so a deleted or renamed module fails CI immediately."""

import importlib
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
MODULES = sorted(
    ".".join(path.relative_to(ROOT).with_suffix("").parts).removesuffix(".__init__")
    for package in ("agents", "api", "cli", "core")
    for path in (ROOT / package).rglob("*.py")
)


@pytest.mark.unit
def test_every_module_imports() -> None:
    failures = []
    for module in MODULES:
        try:
            importlib.import_module(module)
        except ImportError as exc:
            failures.append(f"{module}: {exc}")
    assert not failures, "\n".join(failures)
