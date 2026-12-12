# TV Show Tracker

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Made by Shabd Vyas](https://img.shields.io/badge/Made%20by-Shabd%20Vyas-orange)

A simple command-line tool to track the TV shows you watch, your progress (season and episode), and your ratings. All data is saved locally in JSON.

## Features

- Add shows with title, current season, latest episode reached, status (`watching`, `finished`, `paused`, `plan-to-watch`) and an optional 1–5 rating
- Adding a show you already track updates its progress instead of duplicating it
- List all shows, optionally filtered by status
- Statistics: counts by status, total episodes reached, average rating, top-rated show, and what you are currently watching
- JSON persistence — your data stays on your own machine
- Built-in `--demo` mode with sample data (no setup needed)

## How to Run

```bash
python3 tv_show_tracker.py add "Stranger Things" 4 9 --status finished --rating 5
python3 tv_show_tracker.py add "Breaking Bad" 3 5 --status watching --rating 5
python3 tv_show_tracker.py list
python3 tv_show_tracker.py list --status watching
python3 tv_show_tracker.py stats
python3 tv_show_tracker.py demo
```

Use `--data <file.json>` to store entries in a different file.

## Example Output

```
$ python3 tv_show_tracker.py demo
=== TV Show Tracker demo ===
- Stranger Things: S4E9 [finished] (episode 9 reached), rated 5/5
- Breaking Bad: S3E5 [watching] (episode 5 reached), rated 5/5
- The Office: S2E10 [watching] (episode 10 reached), rated 4/5
- Dark: S1E1 [plan-to-watch] (episode 1 reached)

Total shows tracked: 4
Shows by status: {'finished': 1, 'watching': 2, 'plan-to-watch': 1}
Total episodes reached: 25
Average rating: 4.7/5
Top rated: 'Stranger Things' (5/5)
Currently watching: Breaking Bad, The Office
```

## Author

**Shabd Vyas**
