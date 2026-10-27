#!/usr/bin/env python3
"""Spaced-review scheduler for learn-vault claim notes (standard library only).

Usage (run from the vault root, or pass --vault):
  schedule.py due    [--course SLUG] [--days N] [--all] [--date YYYY-MM-DD]
  schedule.py enroll  CLAIM [CLAIM ...]        [--date YYYY-MM-DD]
  schedule.py record  CLAIM clean|hints|miss   [--date YYYY-MM-DD]

CLAIM is a slug (file name in graph/ without .md), a [[link]], or a path.

Rules:
  enroll: joins the schedule; first review due 1 day later. No-op if already enrolled.
  record: clean -> the next step on the interval ladder (1, 3, 7, 16, 37, 85, 180 days)
          hints -> same interval
          miss  -> back to 1 day
          A claim that isn't enrolled yet is enrolled by its first record.
Fields written to the claim's front matter:
  reviews (list of "YYYY-MM-DD result"), last_reviewed, interval_days, due
"""

import argparse
import datetime as dt
import pathlib
import re
import sys

LADDER = [1, 3, 7, 16, 37, 85, 180]
RESULTS = ("clean", "hints", "miss")
MANAGED = ("reviews", "last_reviewed", "interval_days", "due")


# ---------- front matter (minimal, order-preserving) ----------

def split_note(text):
    """Return (blocks, body). blocks: list of [key, lines] for top-level keys."""
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---", 4)
    if end == -1:
        return None, text
    fm = text[4:end]
    rest = text[end + 4:]
    if rest.startswith("\n"):
        rest = rest[1:]
    blocks = []
    for line in fm.split("\n"):
        m = re.match(r"^([A-Za-z_][\w-]*):", line)
        if m:
            blocks.append([m.group(1), [line]])
        elif blocks:
            blocks[-1][1].append(line)
        else:
            blocks.append([None, [line]])
    return blocks, rest


def join_note(blocks, body):
    lines = []
    for _, ls in blocks:
        lines.extend(ls)
    return "---\n" + "\n".join(lines) + "\n---\n" + body


def scalar(blocks, key):
    for k, ls in blocks:
        if k == key:
            v = ls[0].split(":", 1)[1].strip().strip('"').strip("'")
            return v or None
    return None


def list_items(blocks, key):
    for k, ls in blocks:
        if k == key:
            inline = ls[0].split(":", 1)[1].strip()
            if inline.startswith("["):
                inner = inline.strip("[]").strip()
                return [x.strip().strip('"').strip("'") for x in inner.split(",") if x.strip()]
            return [l.strip()[2:].strip().strip('"').strip("'") for l in ls[1:] if l.strip().startswith("- ")]
    return []


def set_block(blocks, key, lines):
    for b in blocks:
        if b[0] == key:
            b[1] = lines
            return
    blocks.append([key, lines])


# ---------- claims ----------

def resolve(vault, claim):
    c = claim.strip()
    c = re.sub(r"^\[\[|\]\]$", "", c).split("|")[0]
    p = pathlib.Path(c)
    if p.suffix == ".md" and (p.exists() or (vault / p).exists()):
        return p if p.exists() else vault / p
    p = vault / "graph" / (pathlib.Path(c).stem + ".md")
    if not p.exists():
        sys.exit(f"error: no claim note {p}")
    return p


def load(path):
    blocks, body = split_note(path.read_text(encoding="utf-8"))
    if blocks is None:
        sys.exit(f"error: {path} has no front matter")
    return blocks, body


def parse_date(s):
    try:
        return dt.date.fromisoformat(s) if s else None
    except ValueError:
        return None


def write_schedule(path, blocks, body, reviews, last, interval, due):
    set_block(blocks, "reviews", ["reviews:"] + [f"  - {r}" for r in reviews] if reviews else ["reviews: []"])
    set_block(blocks, "last_reviewed", [f"last_reviewed: {last.isoformat()}" if last else "last_reviewed:"])
    set_block(blocks, "interval_days", [f"interval_days: {interval}"])
    set_block(blocks, "due", [f"due: {due.isoformat()}"])
    path.write_text(join_note(blocks, body), encoding="utf-8")


def enroll(vault, claim, today):
    path = resolve(vault, claim)
    blocks, body = load(path)
    if scalar(blocks, "due"):
        print(f"{path.stem}: already enrolled (due {scalar(blocks, 'due')})")
        return
    write_schedule(path, blocks, body, [], None, 1, today + dt.timedelta(days=1))
    print(f"{path.stem}: enrolled, due {(today + dt.timedelta(days=1)).isoformat()}")


def record(vault, claim, result, today):
    path = resolve(vault, claim)
    blocks, body = load(path)
    reviews = list_items(blocks, "reviews")
    try:
        interval = int(scalar(blocks, "interval_days") or 1)
    except ValueError:
        interval = 1
    if result == "clean":
        interval = next((x for x in LADDER if x > interval), LADDER[-1])
    elif result == "miss":
        interval = 1
    reviews.append(f"{today.isoformat()} {result}")
    due = today + dt.timedelta(days=interval)
    write_schedule(path, blocks, body, reviews, today, interval, due)
    print(f"{path.stem}: {result} -> interval {interval}d, due {due.isoformat()}")


# ---------- due list ----------

def course_sessions(vault, course):
    names = set()
    for s in (vault / "sessions").glob("*.md"):
        blocks, _ = split_note(s.read_text(encoding="utf-8"))
        if not blocks:
            continue
        c = scalar(blocks, "course") or ""
        if re.search(rf"topics/{re.escape(course)}/course", c) or c == course:
            names.add(s.stem)
    return names


def first_line(body):
    for line in body.split("\n"):
        t = line.strip()
        if t and not t.startswith("#"):
            return t[:110] + ("…" if len(t) > 110 else "")
    return ""


def due_list(vault, today, days, course, show_all):
    allowed = course_sessions(vault, course) if course else None
    horizon = today + dt.timedelta(days=days)
    rows = []
    for p in sorted((vault / "graph").glob("*.md")):
        blocks, body = split_note(p.read_text(encoding="utf-8"))
        if not blocks or scalar(blocks, "type") != "claim":
            continue
        due = parse_date(scalar(blocks, "due"))
        if due is None:
            continue
        if allowed is not None:
            linked = {re.sub(r"^\[\[|\]\]$", "", s).split("|")[0] for s in list_items(blocks, "sessions")}
            if not linked & allowed:
                continue
        if not show_all and due > horizon:
            continue
        last = parse_date(scalar(blocks, "last_reviewed"))
        rows.append((due, p.stem, last, scalar(blocks, "interval_days"), first_line(body)))
    rows.sort()
    if not rows:
        print("Nothing due." if not show_all else "No scheduled claims.")
        return
    overdue = sum(1 for r in rows if r[0] <= today)
    print(f"{len(rows)} claim(s) listed, {overdue} due today or overdue (today {today.isoformat()}).")
    for due, slug, last, interval, text in rows:
        late = (today - due).days
        status = f"overdue {late}d" if late > 0 else ("due today" if late == 0 else f"due in {-late}d")
        since = f"last reviewed {(today - last).days}d ago" if last else "never reviewed"
        print(f"- {slug} | {status} | {since} | interval {interval}d | {text}")


def main():
    ap = argparse.ArgumentParser(description="learn-vault spaced-review scheduler")
    ap.add_argument("--vault", default=".", help="vault root (default: current folder)")
    ap.add_argument("--date", help="treat this date (YYYY-MM-DD) as today")
    sub = ap.add_subparsers(dest="cmd", required=True)
    d = sub.add_parser("due", help="list due claims, most overdue first")
    d.add_argument("--course", help="only claims from this course's sessions")
    d.add_argument("--days", type=int, default=0, help="include claims due within N days")
    d.add_argument("--all", action="store_true", help="list every scheduled claim")
    e = sub.add_parser("enroll", help="put taught claims on the schedule")
    e.add_argument("claims", nargs="+")
    r = sub.add_parser("record", help="record a review result")
    r.add_argument("claim")
    r.add_argument("result", choices=RESULTS)
    # allow --date after the subcommand too
    for p in (d, e, r):
        p.add_argument("--date", dest="date_sub", help=argparse.SUPPRESS)
    a = ap.parse_args()
    vault = pathlib.Path(a.vault).resolve()
    if not (vault / "graph").is_dir():
        sys.exit(f"error: {vault} has no graph/ folder; run from the vault root or pass --vault")
    when = getattr(a, "date_sub", None) or a.date
    today = dt.date.fromisoformat(when) if when else dt.date.today()
    if a.cmd == "due":
        due_list(vault, today, a.days, a.course, a.all)
    elif a.cmd == "enroll":
        for c in a.claims:
            enroll(vault, c, today)
    else:
        record(vault, a.claim, a.result, today)


if __name__ == "__main__":
    main()
