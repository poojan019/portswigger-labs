"""Read the tracker exported from the Sheet (File > Download > CSV) as tracker.csv."""
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TRACKER = ROOT / "tracker.csv"


def slug(text, max_len=60):
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return s[:max_len].rstrip("-")


def load_labs(path=TRACKER):
    """Return a list of dicts, one per lab. Skips the summary rows above the header."""
    if not path.exists():
        raise SystemExit(
            f"[-] {path.name} not found. Download the tracker Sheet as CSV and save it as {path}"
        )
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    header_idx = next(i for i, r in enumerate(rows) if r and r[0].strip() == "#")
    header = [h.strip() for h in rows[header_idx]]
    labs = []
    for r in rows[header_idx + 1:]:
        if not r or not r[0].strip().isdigit():
            continue
        lab = dict(zip(header, r))
        lab["num"] = int(lab["#"])
        labs.append(lab)
    return labs


def lab_folder(lab):
    """sql-injection/001-sql-injection-vulnerability-in-where-clause-..."""
    return Path(slug(lab["Topic"])) / f"{lab['num']:03d}-{slug(lab['Lab'])}"
