# Trip Splitter (Splitwise-style)

A simple single-file web UI to add people, add expenses, choose split type (equal / shares / exact), and calculate minimal settlements.

## Run locally (preview-friendly)

```bash
python3 server.py
```

Then open:

- http://127.0.0.1:4173/

This server includes a catch-all fallback so unknown routes still load `index.html`.

## Static files

- `index.html` is the main app.
- `index.htm` and `404.html` are compatibility fallbacks for static hosts.

## Notes

- This repo is a static app UI with no backend/database.
