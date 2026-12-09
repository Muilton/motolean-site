#!/usr/bin/env python3
"""Tell search engines (Bing, Yandex, Seznam, Naver and the rest of IndexNow) that the site changed.

Every URL in sitemap.xml is sent to https://api.indexnow.org/indexnow in one request. Bing's index also
feeds Copilot and the web search of ChatGPT, so this is the quickest way to get new facts in front of them.

The key is the name of the one <32 hex>.txt file in the repository root; the file holds the key itself.
GitHub Pages serves the site under /motolean-site/, so the key file sits there too and is passed as
keyLocation, which lets it cover every URL under /motolean-site/.

Run by .github/workflows/indexnow.yml after each Pages deployment; by hand: python3 tools/indexnow.py
(--dry-run prints the request without sending it).
"""
import json
import pathlib
import re
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://muilton.github.io/motolean-site/"
HOST = "muilton.github.io"
ENDPOINT = "https://api.indexnow.org/indexnow"


def key() -> str:
    files = [p for p in ROOT.glob("*.txt") if re.fullmatch(r"[0-9a-f]{32}\.txt", p.name)]
    if len(files) != 1:
        sys.exit(f"expected one IndexNow key file in {ROOT}, found {len(files)}")
    k = files[0].stem
    if files[0].read_text().strip() != k:
        sys.exit(f"{files[0].name} must contain its own name")
    return k


def urls() -> list[str]:
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    locs = [e.text.strip() for e in ET.parse(ROOT / "sitemap.xml").getroot().findall("s:url/s:loc", ns)]
    # Only this site's pages: the key file covers /motolean-site/ and nothing else.
    return [u for u in locs if u.startswith(SITE)]


def main() -> None:
    k = key()
    body = {"host": HOST, "key": k, "keyLocation": f"{SITE}{k}.txt", "urlList": urls()}
    if "--dry-run" in sys.argv:
        print(json.dumps(body, indent=2))
        return
    req = urllib.request.Request(
        ENDPOINT, data=json.dumps(body).encode(), method="POST",
        headers={"Content-Type": "application/json; charset=utf-8"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            print(f"IndexNow: HTTP {r.status} for {len(body['urlList'])} URLs")
    except urllib.error.HTTPError as e:
        # 200/202 are success; 403 means the key file is not live yet or does not match.
        sys.exit(f"IndexNow: HTTP {e.code} {e.read().decode(errors='replace')[:300]}")


if __name__ == "__main__":
    main()
