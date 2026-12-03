#!/usr/bin/env python3
"""
Create the folder, write-up and exploit stub for a lab, by its # in the tracker.

    python scripts/new_lab.py 1
"""
import sys
from datetime import date

from tracker import ROOT, lab_folder, load_labs

if len(sys.argv) != 2 or not sys.argv[1].isdigit():
    raise SystemExit("Usage: python scripts/new_lab.py <lab number from the tracker>")

num = int(sys.argv[1])
lab = next((l for l in load_labs() if l["num"] == num), None)
if lab is None:
    raise SystemExit(f"[-] No lab #{num} in tracker.csv")

folder = ROOT / lab_folder(lab)
if folder.exists():
    raise SystemExit(f"[!] {folder.relative_to(ROOT)} already exists, not overwriting.")
folder.mkdir(parents=True)

rel = folder.relative_to(ROOT).as_posix()
fill = {
    "<LAB TITLE>": lab["Lab"],
    "<TOPIC>": lab["Topic"],
    "<LEVEL>": lab["Level"],
    "<LAB URL>": lab.get("URL", ""),
    "<LAB FOLDER>": rel,
    "<DATE>": date.today().isoformat(),
}
for src, dst in (("WRITEUP.md", "README.md"), ("exploit.py", "exploit.py")):
    text = (ROOT / "templates" / src).read_text(encoding="utf-8")
    for k, v in fill.items():
        text = text.replace(k, v)
    (folder / dst).write_text(text, encoding="utf-8")

print(f"[+] Created {rel}/")
print(f"    README.md   <- write-up")
print(f"    exploit.py  <- run: python {rel}/exploit.py https://LAB-ID.web-security-academy.net")
print("    Drop your 'solved' screenshot in there as solved.png")
