"""
Service layer for loading and querying the dependency registry.
"""

import json
from pathlib import Path
from typing import Optional

_REGISTRY_PATH = Path(__file__).resolve().parent.parent / "dep-registry.json"
_deps: Optional[list] = None


def _load_registry() -> list:
    global _deps
    if _deps is None:
        with open(_REGISTRY_PATH, "r") as f:
            _deps = json.load(f)
    return _deps


def get_all_deps() -> list:
    """Return all dependencies from the registry."""
    return _load_registry()


def find_dep(name: str, version: str) -> Optional[dict]:
    """Find a specific dependency by name and version."""
    for dep in _load_registry():
        if dep["name"] == name and dep["version"] == version:
            return dep
    return None


def search_deps(query: str) -> list:
    """Search dependencies by name or version substring."""
    q = query.lower().strip()
    if not q:
        return []
    return [
        dep
        for dep in _load_registry()
        if q in dep["name"].lower() or q in dep["version"]
    ][:20]


def get_sonatype_url(purl: str) -> str:
    """Generate a Sonatype OSS Index research URL from a PURL."""
    return f"https://ossindex.sonatype.org/component/{purl}"
