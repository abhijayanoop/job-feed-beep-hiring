import json
import os
from pathlib import Path
import subprocess
import sys

import pytest

import app as web


@pytest.fixture
def client(tmp_path, monkeypatch):
    base = {"company": "Acme", "city": "PUNE", "experience": "Fresher"}
    jobs = [dict(base, id="old", title="Data Analyst", posted_on="2026-01-01"),
            dict(base, id="new", title="Senior ANALYST", posted_on="2026-12-01"),
            dict(base, id="engineer", title="Engineer", posted_on="2026-11-01"),
            dict(base, id="experienced", title="Analyst", experience="3 years", posted_on="2026-12-02"),
            dict(base, id="other-city", title="Analyst", city="Mumbai", posted_on="2026-10-01")]
    path = tmp_path / "jobs.json"
    path.write_text(json.dumps(jobs), encoding="utf-8")
    monkeypatch.setattr(web, "DATA_PATH", path)
    return web.app.test_client()


def test_jobs_returns_plain_json_fresher_array_newest_first(client):
    response = client.get("/jobs")
    assert response.status_code == 200
    assert response.mimetype == "application/json"
    assert isinstance(response.json, list)
    assert [job["id"] for job in response.json] == ["new", "engineer", "other-city", "old"]
    assert response.json[0]["city"] == "Pune"


@pytest.mark.parametrize("query", [{"city": "Pune", "q": "analyst"}, {"city": " PUNE ", "q": " ANALYST "}])
def test_jobs_pune_analyst_example(client, query):
    assert [job["id"] for job in client.get("/jobs", query_string=query).json] == ["new", "old"]


@pytest.mark.parametrize("query", [{}, {"city": "", "q": ""}, {"city": "   ", "q": "   "}])
def test_jobs_omitted_and_blank_filters(client, query):
    assert len(client.get("/jobs", query_string=query).json) == 4


def test_jobs_no_matches_is_successful_empty_array(client):
    response = client.get("/jobs?city=Nowhere&q=analyst")
    assert response.status_code == 200
    assert response.json == []


def test_real_dataset_is_available_outside_project_directory(tmp_path):
    root = str(Path(__file__).resolve().parents[1])
    script = "from app import app; r = app.test_client().get('/jobs'); assert r.status_code == 200; assert isinstance(r.json, list) and len(r.json) > 0; assert r.json[0]['posted_on'] >= r.json[-1]['posted_on']"
    result = subprocess.run([sys.executable, "-c", script], cwd=tmp_path,
                            env=dict(os.environ, PYTHONPATH=root), capture_output=True, text=True)
    assert result.returncode == 0, result.stderr


@pytest.mark.parametrize("unavailable", ["missing", "directory"])
def test_unavailable_dataset_is_an_observable_error(tmp_path, monkeypatch, unavailable):
    path = tmp_path / "missing.json" if unavailable == "missing" else tmp_path
    monkeypatch.setattr(web, "DATA_PATH", path)
    monkeypatch.setitem(web.app.config, "TESTING", True)
    with pytest.raises(OSError):
        web.app.test_client().get("/jobs")
