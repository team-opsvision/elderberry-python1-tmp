"""Tests for the explorer views."""

import json

import pytest
from django.test import Client


@pytest.fixture
def client():
    return Client()


@pytest.mark.django_db(databases=[])
def test_home_page(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"elderberry-python1" in response.content
    assert b"Dependency Explorer" in response.content


@pytest.mark.django_db(databases=[])
def test_dep_detail_page(client):
    response = client.get("/dep/django/5.2")
    assert response.status_code == 200
    assert b"django" in response.content
    assert b"5.2" in response.content
    assert b"ossindex.sonatype.org" in response.content


@pytest.mark.django_db(databases=[])
def test_dep_detail_not_found(client):
    response = client.get("/dep/nonexistent/0.0.0")
    assert response.status_code == 404


@pytest.mark.django_db(databases=[])
def test_info_endpoint(client):
    response = client.get("/info")
    assert response.status_code == 200
    data = json.loads(response.content)
    assert data["name"] == "elderberry-python1"
    assert data["ecosystem"] == "Python 3.12"
    assert data["framework"] == "Django"
    assert data["port"] == 8086
    assert "depCount" in data


@pytest.mark.django_db(databases=[])
def test_health_endpoint(client):
    response = client.get("/health")
    assert response.status_code == 200
    data = json.loads(response.content)
    assert data["status"] == "UP"


@pytest.mark.django_db(databases=[])
def test_search_api(client):
    response = client.get("/api/search?q=django")
    assert response.status_code == 200
    data = json.loads(response.content)
    assert isinstance(data, list)
    assert len(data) > 0


@pytest.mark.django_db(databases=[])
def test_search_api_empty(client):
    response = client.get("/api/search?q=")
    assert response.status_code == 200
    data = json.loads(response.content)
    assert data == []
