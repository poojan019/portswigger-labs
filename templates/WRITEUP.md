# <LAB TITLE>

| | |
|---|---|
| **Topic** | <TOPIC> |
| **Level** | <LEVEL> |
| **Lab** | [Open on PortSwigger](<LAB URL>) |
| **Solved** | <DATE> |
| **Hints used?** | No / Yes (which one) |

## Goal
<!-- One line: what the lab asks you to do. -->

## Recon: what I noticed
<!-- Which request/parameter looked interesting, and why. -->

## The vulnerability
<!-- Explain it like you'd explain it to a teammate. -->

## Exploit
Request I sent (from Burp):
```http
GET /path?param=PAYLOAD HTTP/2
Host: LAB-ID.web-security-academy.net
```

Payload:
```
PAYLOAD
```

Why it works:
<!-- Show what the server-side code/query probably looked like before and after your input. -->

## Automated
```bash
python <LAB FOLDER>/exploit.py https://LAB-ID.web-security-academy.net
```

![Solved](solved.png)

## How to fix it
<!-- The developer's view: parameterised queries, allow-lists, etc. -->

## What I learned
<!-- 1–3 bullets. Future you will thank you. -->
