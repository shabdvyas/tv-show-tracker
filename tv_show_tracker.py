#!/usr/bin/env python3
"""TV Show Tracker - track shows you watch, your progress, and ratings.

Data is stored as JSON in tv_data.json (or the path given with --data).
"""
import argparse
import json
import os
import statistics
import tempfile
from collections import Counter

DEFAULT_DATA = "tv_data.json"
STATUSES = ("watching", "finished", "paused", "plan-to-watch")


def load(path):
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def save(path, shows):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(shows, f, indent=2)


def add_show(path, title, season, episode, status, rating):
    shows = load(path)
    for s in shows:
        if s["title"].lower() == title.lower():
            s.update({"season": season, "episode": episode, "status": status, "rating": rating})
            save(path, shows)
            print(f"Updated '{title}': S{season}E{episode} [{status}].")
            return
    shows.append({"title": title, "season": season, "episode": episode, "status": status, "rating": rating})
    save(path, shows)
    print(f"Added '{title}': S{season}E{episode} [{status}].")


def show_list(path, status=None):
    shows = load(path)
    if status:
        shows = [s for s in shows if s["status"] == status]
    if not shows:
        print("No shows tracked yet. Use 'add' to track your first show.")
        return
    for s in shows:
        rating = f", rated {s['rating']}/5" if s.get("rating") else ""
        print(f"- {s['title']}: S{s['season']}E{s['episode']} [{s['status']}] (episode {s['episode']} reached){rating}")


def show_stats(shows):
    if not shows:
        print("No shows tracked yet.")
        return
    ratings = [s["rating"] for s in shows if s.get("rating")]
    print(f"Total shows tracked: {len(shows)}")
    print("Shows by status:", dict(Counter(s["status"] for s in shows)))
    print(f"Total episodes reached: {sum(s['episode'] for s in shows)}")
    if ratings:
        print(f"Average rating: {statistics.mean(ratings):.1f}/5")
        best = max(shows, key=lambda s: s.get("rating") or 0)
        print(f"Top rated: '{best['title']}' ({best['rating']}/5)")
    watching = [s["title"] for s in shows if s["status"] == "watching"]
    if watching:
        print("Currently watching:", ", ".join(watching))


def demo():
    sample = [
        {"title": "Stranger Things", "season": 4, "episode": 9, "status": "finished", "rating": 5},
        {"title": "Breaking Bad", "season": 3, "episode": 5, "status": "watching", "rating": 5},
        {"title": "The Office", "season": 2, "episode": 10, "status": "watching", "rating": 4},
        {"title": "Dark", "season": 1, "episode": 1, "status": "plan-to-watch", "rating": None},
    ]
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "tv_data.json")
        save(path, sample)
        print("=== TV Show Tracker demo ===")
        show_list(path)
        print()
        show_stats(load(path))


def main():
    parser = argparse.ArgumentParser(description="TV Show Tracker - track shows and your progress.")
    parser.add_argument("--data", default=DEFAULT_DATA, help="Path to the JSON data file")
    sub = parser.add_subparsers(dest="command")
    p_add = sub.add_parser("add", help="Add or update a show")
    p_add.add_argument("title", help="Show title")
    p_add.add_argument("season", type=int, help="Current season number")
    p_add.add_argument("episode", type=int, help="Latest episode reached")
    p_add.add_argument("--status", default="watching", choices=STATUSES, help="Watch status")
    p_add.add_argument("--rating", type=int, choices=range(1, 6), default=None, help="Rating 1-5")
    p_list = sub.add_parser("list", help="List tracked shows")
    p_list.add_argument("--status", choices=STATUSES, default=None, help="Filter by status")
    sub.add_parser("stats", help="Show TV statistics")
    sub.add_parser("demo", help="Run a demo with sample data")
    args = parser.parse_args()
    if args.command == "add":
        if args.season < 1 or args.episode < 1:
            parser.error("Season and episode must be 1 or higher.")
        add_show(args.data, args.title, args.season, args.episode, args.status, args.rating)
    elif args.command == "list":
        show_list(args.data, args.status)
    elif args.command == "stats":
        show_stats(load(args.data))
    elif args.command == "demo":
        demo()
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
