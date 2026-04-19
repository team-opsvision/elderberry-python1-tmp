"""Tests for the dependency registry service."""

from explorer import services


def test_get_all_deps_returns_list():
    deps = services.get_all_deps()
    assert isinstance(deps, list)
    assert len(deps) > 0


def test_get_all_deps_has_expected_fields():
    deps = services.get_all_deps()
    for dep in deps:
        assert "name" in dep
        assert "version" in dep
        assert "purl" in dep
        assert "description" in dep


def test_find_dep_existing():
    dep = services.find_dep("django", "5.2")
    assert dep is not None
    assert dep["name"] == "django"
    assert dep["version"] == "5.2"


def test_find_dep_not_found():
    dep = services.find_dep("nonexistent", "0.0.0")
    assert dep is None


def test_search_deps_by_name():
    results = services.search_deps("django")
    assert len(results) > 0
    assert all("django" in r["name"].lower() for r in results)


def test_search_deps_by_version():
    results = services.search_deps("5.2")
    assert len(results) > 0


def test_search_deps_empty_query():
    results = services.search_deps("")
    assert results == []


def test_search_deps_max_results():
    results = services.search_deps("a")
    assert len(results) <= 20


def test_get_sonatype_url():
    url = services.get_sonatype_url("pkg:pypi/django@5.2")
    assert url == "https://ossindex.sonatype.org/component/pkg:pypi/django@5.2"
