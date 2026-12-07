# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.
Run the tests: `pip install pytest && pytest -q`. Three tests fail today. See `ISSUE.md`.

## What I added (Beep task, backend track)
- **Live page:** https://tanishh-codes.github.io/beep-job-feed/ (fresher feed with a city filter and search; GitHub Pages)
- **API:** `pip install -r requirements.txt` then `uvicorn api.index:app --reload` and open http://127.0.0.1:8000/jobs?city=Pune&q=analyst
- **Tests:** `pytest -q` passes 7/7. Read `NOTES.md` for what broke and what changed.
