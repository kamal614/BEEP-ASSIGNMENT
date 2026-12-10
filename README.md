# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.
Run the tests: `pip install pytest && pytest -q`. Three tests fail today. See `ISSUE.md`.

## API

Run `python -m jobfeed.server`, then request
`GET http://127.0.0.1:8000/jobs?city=Pune&q=analyst`. Results are JSON,
fresher-only by default, and sorted newest first.

## Netlify

Netlify serves the same endpoint using the included serverless function. After
deploying, request `/jobs?city=Pune&q=analyst` from the site's URL.
