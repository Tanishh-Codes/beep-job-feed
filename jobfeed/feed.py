"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}
DEFAULT_DATA = Path(__file__).resolve().parent.parent / "data" / "jobs.json"

def load(path=DEFAULT_DATA):
    with open(path, encoding="utf-8") as f:
        return json.load(f)

def normalize_city(city):
    c = " ".join((city or "").split())          # trim and collapse inner spaces
    return CITY_ALIASES.get(c.lower(), c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = (experience or "").lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return min(int(n) for n in nums) if nums else None

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1

def _canonical_url(url):
    """Drop utm_* tracking params and fragments so the same post compares equal."""
    if not url:
        return None
    p = urlsplit(url.strip())
    query = [(k, v) for k, v in parse_qsl(p.query) if not k.lower().startswith("utm_")]
    return urlunsplit((p.scheme.lower(), p.netloc.lower(), p.path.rstrip("/"), urlencode(query), ""))

def _norm(text):
    return " ".join((text or "").lower().split())

def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city), ignoring case,
    spacing, city aliases and tracking params on the URL."""
    seen_keys, seen_urls, out = set(), set(), []
    for j in jobs:
        k = (_norm(j["company"]), _norm(j["title"]), normalize_city(j["city"]).lower())
        u = _canonical_url(j.get("url"))
        if k in seen_keys or (u and u in seen_urls):
            continue
        seen_keys.add(k)
        if u:
            seen_urls.add(u)
        out.append(j)
    return out

def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]

def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Filter jobs by city (aliases and case ignored) and a substring of the title.
    Returns cleaned, de-duplicated posts sorted newest first."""
    if fresher_only:
        pool = fresher_feed(jobs)
    else:
        pool = [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs)]
    if city and city.strip():
        want = normalize_city(city)
        pool = [j for j in pool if j["city"] == want]
    if role_contains and role_contains.strip():
        q = _norm(role_contains)
        pool = [j for j in pool if q in _norm(j["title"])]
    # ISO dates sort correctly as strings; id breaks ties so order is stable
    return sorted(pool, key=lambda j: (j.get("posted_on") or "", j.get("id") or ""), reverse=True)
