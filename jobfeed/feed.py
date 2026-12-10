"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json
import re

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path="data/jobs.json"):
    with open(path) as f:
        return json.load(f)

def normalize_city(city):
    """Return a consistently cased city name, including known aliases."""
    c = city.strip().casefold()
    return CITY_ALIASES.get(c, c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return min(map(int, nums)) if nums else None

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1

def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city)."""
    seen, out = set(), []
    for j in jobs:
        k = (
            j["company"].strip().casefold(),
            j["title"].strip().casefold(),
            normalize_city(j["city"]).casefold(),
        )
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out

def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]


def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Search cleaned jobs, returning the newest posts first.

    ``city`` and ``role_contains`` are case-insensitive.  By default only jobs
    accepting candidates with up to one year of experience are returned.
    """
    cleaned = (
        fresher_feed(jobs)
        if fresher_only
        else [dict(job, city=normalize_city(job["city"])) for job in dedupe(jobs)]
    )

    if city:
        wanted_city = normalize_city(city).casefold()
        cleaned = [job for job in cleaned if job["city"].casefold() == wanted_city]
    if role_contains:
        query = role_contains.strip().casefold()
        cleaned = [job for job in cleaned if query in job["title"].casefold()]

    return sorted(cleaned, key=lambda job: job.get("posted_on", ""), reverse=True)
