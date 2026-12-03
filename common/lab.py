"""
Shared helpers for every exploit script.

Usage inside an exploit:
    from common.lab import get_args, make_session, is_solved
"""
import argparse
import sys

import requests
import urllib3

SOLVED_MARKER = "Congratulations, you solved the lab!"


def get_args(description="PortSwigger lab exploit"):
    """Read the lab URL (and optional --proxy) from the command line."""
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("url", help="Lab URL, e.g. https://0a1b2c.web-security-academy.net")
    parser.add_argument(
        "--proxy",
        action="store_true",
        help="Send traffic through Burp (127.0.0.1:8080) so you can watch it",
    )
    args = parser.parse_args()
    args.url = args.url.rstrip("/")
    return args


def make_session(use_proxy=False):
    """A requests session, optionally routed through Burp."""
    s = requests.Session()
    s.headers["User-Agent"] = "Mozilla/5.0 (portswigger-labs exploit)"
    if use_proxy:
        urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
        s.proxies = {"http": "http://127.0.0.1:8080", "https": "http://127.0.0.1:8080"}
        s.verify = False  # Burp re-signs TLS with its own certificate
    return s


def is_solved(session, url):
    """Reload the lab home page and look for the success banner."""
    r = session.get(url)
    return SOLVED_MARKER in r.text


def finish(session, url):
    """Print the result and exit with a useful status code."""
    if is_solved(session, url):
        print("[+] Lab solved! 🎉")
        sys.exit(0)
    print("[-] Not solved yet. Run with --proxy and check the requests in Burp.")
    sys.exit(1)
