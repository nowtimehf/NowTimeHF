#!/usr/bin/env python3
"""Instagram Reels scoreboard from a Buffer list_posts dump (includeMetrics: true).

Usage: python3 scripts/ig_metrics.py content/reels/trials/data/ig-posts-YYYY-MM-DD.json [trials.csv]

Prints every Buffer-published Reel with views, avg watch, saves+shares per 100 views,
and a lane label (main / trial) using content/reels/trials/trials.csv (buffer_id column).
Winner rule for trials (read at >=72h): views >= 1.5x trial median AND
(avg watch >= 6.0s OR saves+shares >= 1.0 per 100 views).
"""
import csv, json, statistics, sys
from datetime import datetime, timezone, timedelta

dump = json.load(open(sys.argv[1]))
trial_ids = {}
if len(sys.argv) > 2:
    for r in csv.DictReader(open(sys.argv[2])):
        if r.get("buffer_id"):
            trial_ids[r["buffer_id"]] = r
now = datetime.now(timezone.utc)
rows = []
for e in dump["edges"]:
    n = e["node"]
    m = n.get("metrics") or {}
    if isinstance(m, list):
        m = {x.get("type"): x.get("value") for x in m}
    if n.get("via") != "buffer" or n.get("status") != "sent" or not m.get("views"):
        continue
    due = datetime.fromisoformat(n["dueAt"].replace("Z", "+00:00"))
    v = m["views"]
    ss = (m.get("saves") or 0) + (m.get("shares") or 0)
    rows.append(dict(
        date=due.strftime("%Y-%m-%d"), age_h=int((now - due).total_seconds() // 3600),
        lane="trial" if n["id"] in trial_ids else "main", id=n["id"],
        views=v, reach=m.get("reach"), avg_watch=m.get("averageTimeWatched") or 0,
        ss100=round(100 * ss / v, 2), saves=m.get("saves") or 0, shares=m.get("shares") or 0,
        comments=m.get("comments") or 0,
        clip=(n["assets"][0]["source"].rsplit("/", 1)[-1] if n.get("assets") else ""),
        hook=(n.get("text") or "").split("\n")[0][:60],
    ))
rows.sort(key=lambda r: r["date"])
for lane in ("main", "trial"):
    lr = [r for r in rows if r["lane"] == lane]
    if not lr:
        continue
    med_v = statistics.median(r["views"] for r in lr)
    med_w = statistics.median(r["avg_watch"] for r in lr)
    print(f"\n== {lane.upper()} lane: {len(lr)} reels | median views {med_v:.0f} | median avg watch {med_w:.2f}s ==")
    print(f"{'date':10} {'views':>6} {'watch':>6} {'ss/100':>6}  verdict   clip | hook")
    for r in lr:
        verdict = ""
        if lane == "trial":
            if r["age_h"] < 72:
                verdict = "too early"
            elif r["views"] >= 1.5 * med_v and (r["avg_watch"] >= 6.0 or r["ss100"] >= 1.0):
                verdict = "WINNER"
            elif r["views"] < 0.5 * med_v:
                verdict = "drop"
            else:
                verdict = "hold"
        elif r["views"] >= 1.5 * med_v:
            verdict = "top"
        print(f"{r['date']:10} {r['views']:>6} {r['avg_watch']:>6.2f} {r['ss100']:>6}  {verdict:9} {r['clip']} | {r['hook']}")
