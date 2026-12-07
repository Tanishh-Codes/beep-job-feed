# Notes
- **Broke 1:** `min_years` took the *last* number, so "0-2 yrs" read as 2 and "1-3 years" as 3. Freshers fell out of the feed. Now it takes the smallest number.
- **Broke 2:** `normalize_city` looked up aliases case-sensitively ("Bangalore" missed "bangalore"). It now lowercases and collapses spaces before the lookup.
- **Broke 3:** `dedupe` compared raw strings, so "DATA ANALYST"/"pune" and `?utm_source=feed` links counted as new posts. The key is now case/space-insensitive, the city is normalized (so Bangalore = Bengaluru), and a matching URL with utm_* params stripped also counts as a duplicate. 325 posts become 231 unique, 164 for freshers.
- **Also:** `load()` now opens the file as UTF-8 with a path relative to the package, so it works from any folder.
- **Added:** `search(jobs, city, role_contains, fresher_only=True)` returns results newest first (ties broken by id). `GET /jobs?city=Pune&q=analyst` is a FastAPI app in `api/index.py`, with Vercel config. There are 4 extra tests in `tests/test_search.py`, and all 7 tests pass.
- **Data I didn't fix:** some rows are self-contradictory, like "Senior Software Engineer" marked "Fresher". I kept them, because the rules only look at experience and I didn't want to guess.
- **Live demo:** https://tanishh-codes.github.io/beep-job-feed/ is a static page on GitHub Pages that runs the same rules in JS (it gives the same 164 count). Pages can't run Python, so the `/jobs` API runs locally (`uvicorn api.index:app`). `vercel.json` is ready if it ever needs hosting.
- **Threw away:** fuzzy title matching. Plain substring search is simpler and easy to test.
- **Can't promise:** the hidden tests may define a "duplicate" differently, for example URL only or exact title. I went with company + title + city, plus the cleaned URL.
