# PortSwigger Web Security Academy: write-ups & exploit scripts

My solutions to the [PortSwigger Web Security Academy](https://portswigger.net/web-security) labs.
Each lab has a write-up (what was vulnerable, the payload, why it works, how to fix it) and a
Python script that solves it in one command.

> Solved by hand in Burp first, then automated. No copy-pasting solutions.

## Progress

<!-- PROGRESS:START -->
_Run `python scripts/update_readme.py` to fill this in._
<!-- PROGRESS:END -->

## Repo layout

```
<topic>/<###>-<lab-name>/
    README.md     write-up
    exploit.py    automated solve
    solved.png    proof
common/lab.py     shared helpers (session, Burp proxy, solved check)
templates/        write-up + exploit templates
scripts/          new_lab.py, update_readme.py
```

## Running an exploit

```bash
pip install -r requirements.txt
python sql-injection/001-.../exploit.py https://YOUR-LAB-ID.web-security-academy.net
python sql-injection/001-.../exploit.py https://YOUR-LAB-ID.web-security-academy.net --proxy   # watch it in Burp
```

Lab instances are temporary. Start the lab on PortSwigger first, then pass its URL.

## My workflow

1. Read the topic material, then solve the lab **by hand** in Burp
2. `python scripts/new_lab.py <#>` to create the folder from the templates
3. Write the exploit script and the write-up, then add a screenshot
4. Mark it solved in my tracker, export it as `tracker.csv`, then `python scripts/update_readme.py`
5. Commit and push

---
*For learning only. These labs are PortSwigger's deliberately vulnerable apps.*
