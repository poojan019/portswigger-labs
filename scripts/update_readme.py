#!/usr/bin/env python3
"""
Rebuild the progress section of README.md from tracker.csv.

    python scripts/update_readme.py
"""
from collections import OrderedDict
from datetime import date

from tracker import ROOT, lab_folder, load_labs

START, END = "<!-- PROGRESS:START -->", "<!-- PROGRESS:END -->"
LEVELS = ["Apprentice", "Practitioner", "Expert"]
SOLVED = {"Solved", "Solved w/ hint"}


def bar(done, total, width=20):
    filled = round(width * done / total) if total else 0
    return "█" * filled + "░" * (width - filled)


labs = load_labs()
solved = [l for l in labs if l["Status"] in SOLVED]

by_topic = OrderedDict()
for l in labs:
    by_topic.setdefault(l["Topic"], []).append(l)

lines = [
    f"**{len(solved)} / {len(labs)} labs solved** `{bar(len(solved), len(labs))}` "
    f"{len(solved) * 100 // len(labs)}%  ",
    f"_Last updated {date.today().isoformat()}_",
    "",
    "| Topic | " + " | ".join(LEVELS) + " | Total |",
    "|---|" + ":---:|" * (len(LEVELS) + 1),
]
for topic, items in by_topic.items():
    cells = []
    for lvl in LEVELS:
        total = sum(1 for l in items if l["Level"] == lvl)
        done = sum(1 for l in items if l["Level"] == lvl and l["Status"] in SOLVED)
        cells.append("-" if total == 0 else ("✅ " if done == total else "") + f"{done}/{total}")
    done_t = sum(1 for l in items if l["Status"] in SOLVED)
    lines.append(f"| {topic} | " + " | ".join(cells) + f" | {done_t}/{len(items)} |")

lines += ["", "### Solved labs", ""]
if solved:
    lines += ["| # | Lab | Level | Write-up |", "|---|---|---|---|"]
    for l in sorted(solved, key=lambda l: l["num"]):
        folder = lab_folder(l)
        writeup = f"[write-up]({folder.as_posix()}/)" if (ROOT / folder).exists() else "-"
        hint = " (hint)" if l["Status"] == "Solved w/ hint" else ""
        lines.append(f"| {l['num']} | [{l['Lab']}]({l.get('URL', '')}) | {l['Level']}{hint} | {writeup} |")
else:
    lines.append("_None yet. First blood incoming._ 🩸")

readme = ROOT / "README.md"
text = readme.read_text(encoding="utf-8")
before, rest = text.split(START, 1)
_, after = rest.split(END, 1)
readme.write_text(before + START + "\n" + "\n".join(lines) + "\n" + END + after, encoding="utf-8")
print(f"[+] README updated: {len(solved)}/{len(labs)} solved")
