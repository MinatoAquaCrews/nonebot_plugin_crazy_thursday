"""Regression for issue #34: httpx must allow 0.24+ (not poetry caret ^0.23.0)."""

from pathlib import Path

try:
    import tomllib
except ModuleNotFoundError:  # Python < 3.11
    import tomli as tomllib  # type: ignore

from packaging.specifiers import SpecifierSet


ROOT = Path(__file__).resolve().parents[1]


def _httpx_spec() -> str:
    data = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    deps = data["tool"]["poetry"]["dependencies"]
    return deps["httpx"]


def test_httpx_constraint_allows_modern_minor_versions():
    """`^0.23.0` means >=0.23.0,<0.24.0 and conflicts with newer nonebot stacks."""
    raw = _httpx_spec()
    assert not raw.startswith("^"), (
        f"httpx still uses poetry caret {raw!r}; expected a lower-bound like >=0.23.0"
    )
    spec = SpecifierSet(raw)
    assert "0.23.0" in spec
    assert "0.24.0" in spec
    assert "0.27.2" in spec
