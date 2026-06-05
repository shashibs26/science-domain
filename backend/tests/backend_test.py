"""Backend API tests for Scientist Portfolio."""
import os
import pytest
import requests

BASE_URL = os.environ.get("REACT_APP_BACKEND_URL", "https://scientist-hub-2.preview.emergentagent.com").rstrip("/")
ADMIN_EMAIL = "admin@portfolio.com"
ADMIN_PASSWORD = "ScientistAdmin2025!"


@pytest.fixture(scope="session")
def api():
    s = requests.Session()
    s.headers.update({"Content-Type": "application/json"})
    return s


@pytest.fixture(scope="session")
def token(api):
    r = api.post(f"{BASE_URL}/api/auth/login",
                 json={"email": ADMIN_EMAIL, "password": ADMIN_PASSWORD})
    assert r.status_code == 200, f"login failed: {r.status_code} {r.text}"
    data = r.json()
    assert "access_token" in data and "user" in data
    return data["access_token"]


@pytest.fixture(scope="session")
def auth_headers(token):
    return {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}


# Health
def test_health(api):
    r = api.get(f"{BASE_URL}/api/health")
    assert r.status_code == 200
    assert r.json().get("status") == "ok"


# Public GETs
@pytest.mark.parametrize("path", ["/api/profile", "/api/research", "/api/publications",
                                   "/api/cv", "/api/lab", "/api/posts"])
def test_public_get(api, path):
    r = api.get(f"{BASE_URL}{path}")
    assert r.status_code == 200, f"{path} -> {r.status_code}"
    body = r.json()
    if path in ("/api/profile", "/api/lab"):
        assert isinstance(body, dict) and len(body) > 0
    else:
        assert isinstance(body, list) and len(body) > 0


def test_get_post_by_slug(api):
    r = api.get(f"{BASE_URL}/api/posts/new-paper-nbme-2025")
    assert r.status_code == 200
    assert r.json()["slug"] == "new-paper-nbme-2025"


def test_get_post_not_found(api):
    r = api.get(f"{BASE_URL}/api/posts/does-not-exist-xyz")
    assert r.status_code == 404


# Auth
def test_login_invalid(api):
    r = api.post(f"{BASE_URL}/api/auth/login",
                 json={"email": ADMIN_EMAIL, "password": "wrong"})
    assert r.status_code == 401


def test_me_with_bearer(api, auth_headers):
    r = api.get(f"{BASE_URL}/api/auth/me", headers=auth_headers)
    assert r.status_code == 200
    assert r.json()["email"] == ADMIN_EMAIL


def test_me_without_token(api):
    r = requests.get(f"{BASE_URL}/api/auth/me")
    assert r.status_code == 401


def test_logout(api, auth_headers):
    r = api.post(f"{BASE_URL}/api/auth/logout", headers=auth_headers)
    assert r.status_code == 200


# Protected mutations - 401 without auth
@pytest.mark.parametrize("method,path,body", [
    ("PUT", "/api/profile", {"name": "x", "title": "y", "tagline": "z", "affiliation": "a",
                              "location": "b", "email": "c@d.e", "bio": "f"}),
    ("POST", "/api/research", {"title": "x", "summary": "y"}),
    ("POST", "/api/publications", {"title": "x", "authors": "a", "venue": "v", "year": 2024}),
    ("POST", "/api/cv", {"category": "skill", "title": "x"}),
    ("PUT", "/api/lab", {"name": "n", "description": "d"}),
    ("POST", "/api/posts", {"title": "t", "slug": "s-x", "body": "b"}),
])
def test_unauthenticated_mutations(api, method, path, body):
    r = api.request(method, f"{BASE_URL}{path}", json=body)
    assert r.status_code == 401, f"{method} {path} expected 401 got {r.status_code}"


# Profile update
def test_profile_update_persists(api, auth_headers):
    cur = api.get(f"{BASE_URL}/api/profile").json()
    new_loc = cur.get("location", "") + " "
    cur["location"] = new_loc.strip() or "Cambridge, MA"
    cur["name"] = cur.get("name", "Dr. Aria Chen")
    r = api.put(f"{BASE_URL}/api/profile", json=cur, headers=auth_headers)
    assert r.status_code == 200
    g = api.get(f"{BASE_URL}/api/profile").json()
    assert g["name"] == cur["name"]


# Research CRUD
def test_research_crud(api, auth_headers):
    payload = {"title": "TEST_proj", "summary": "TEST", "tags": ["TEST"], "year": 2025}
    r = api.post(f"{BASE_URL}/api/research", json=payload, headers=auth_headers)
    assert r.status_code == 200
    created = r.json()
    pid = created["id"]
    # update
    payload["title"] = "TEST_proj_updated"
    r2 = api.put(f"{BASE_URL}/api/research/{pid}", json=payload, headers=auth_headers)
    assert r2.status_code == 200
    assert r2.json()["title"] == "TEST_proj_updated"
    # list contains
    items = api.get(f"{BASE_URL}/api/research").json()
    assert any(i["id"] == pid for i in items)
    # delete
    r3 = api.delete(f"{BASE_URL}/api/research/{pid}", headers=auth_headers)
    assert r3.status_code == 200
    items2 = api.get(f"{BASE_URL}/api/research").json()
    assert not any(i["id"] == pid for i in items2)


# Publication create + delete
def test_publication_create_delete(api, auth_headers):
    payload = {"title": "TEST_pub", "authors": "A", "venue": "V", "year": 2024, "topic": "TEST"}
    r = api.post(f"{BASE_URL}/api/publications", json=payload, headers=auth_headers)
    assert r.status_code == 200
    pid = r.json()["id"]
    api.delete(f"{BASE_URL}/api/publications/{pid}", headers=auth_headers)


# Post create + delete
def test_post_create_delete(api, auth_headers):
    payload = {"title": "TEST_post", "slug": "test-post-xyz-001", "body": "hello", "tags": ["TEST"]}
    api.delete(f"{BASE_URL}/api/posts/_pre_clean_", headers=auth_headers)
    r = api.post(f"{BASE_URL}/api/posts", json=payload, headers=auth_headers)
    assert r.status_code == 200
    pid = r.json()["id"]
    g = api.get(f"{BASE_URL}/api/posts/test-post-xyz-001")
    assert g.status_code == 200
    api.delete(f"{BASE_URL}/api/posts/{pid}", headers=auth_headers)
