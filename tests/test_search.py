from fastapi.testclient import TestClient

from api.index import app
from jobfeed.feed import load, search

JOBS = load()


def test_search_city_alias_and_query():
    res = search(JOBS, city="bangalore", role_contains="frontend")
    assert res and all(j["city"] == "Bengaluru" for j in res)
    assert all("frontend" in j["title"].lower() for j in res)


def test_search_is_newest_first_and_fresher_only():
    res = search(JOBS, city="Pune")
    dates = [j["posted_on"] for j in res]
    assert dates == sorted(dates, reverse=True)
    assert all(j["experience"] not in ("3-5 years", "5+ years", "2+ years") for j in res)


def test_search_no_duplicates():
    res = search(JOBS, fresher_only=False)
    keys = [(j["company"].lower(), j["title"].lower(), j["city"]) for j in res]
    assert len(keys) == len(set(keys))


def test_endpoint():
    r = TestClient(app).get("/jobs", params={"city": "Pune", "q": "analyst"})
    assert r.status_code == 200
    body = r.json()
    assert body["count"] == len(body["jobs"]) > 0
    assert all(j["city"] == "Pune" and "analyst" in j["title"].lower() for j in body["jobs"])
