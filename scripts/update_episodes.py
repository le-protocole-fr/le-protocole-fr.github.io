#!/usr/bin/env python3
"""Fetch the channel's latest videos from the public YouTube RSS feed and write episodes.json.
Set CHANNEL_ID (starts with UC...) as a repository variable or edit below."""
import json, os, re, urllib.request, xml.etree.ElementTree as ET

CHANNEL_ID = os.environ.get("CHANNEL_ID", "").strip() or "UCgVR96QlJo3IdZPCPi0jHKg"
OUT = os.path.join(os.path.dirname(__file__), "..", "episodes.json")
NS = {"a": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015",
      "media": "http://search.yahoo.com/mrss/"}
CATS = [
    ("Ukraine & Russie", r"ukrain|russ|poutine|putin|zelensk|kiev|kyiv|kremlin|moscou|lavrov"),
    ("Iran & Moyen-Orient", r"iran|isra|gaza|ormuz|hormuz|liban|syrie|moyen-orient"),
    ("NATO & Europe", r"otan|nato|europ|macron|merz|bruxelles|\bue\b|allemagne|france"),
    ("États-Unis & élections", r"élection|election|sénat|senat|congrès|congres|républicain|démocrate|vance|midterm|cour suprême"),
]

def category(text):
    t = text.lower()
    for name, pat in CATS:
        if re.search(pat, t):
            return name
    return "Autres"

def main():
    if not CHANNEL_ID:
        print("CHANNEL_ID not set; leaving episodes.json unchanged"); return
    url = f"https://www.youtube.com/feeds/videos.xml?channel_id={CHANNEL_ID}"
    root = ET.fromstring(urllib.request.urlopen(url, timeout=30).read())
    try:
        old = {e["id"]: e for e in json.load(open(OUT, encoding="utf-8"))}
    except Exception:
        old = {}
    for e in root.findall("a:entry", NS):
        vid = e.find("yt:videoId", NS).text
        title = e.find("a:title", NS).text or ""
        desc = e.find("media:group/media:description", NS)
        desc = (desc.text or "") if desc is not None else ""
        summary = desc.split("\n\n")[0][:300]
        if "/shorts/" in (e.find("a:link", NS).get("href") or ""):
            continue
        old[vid] = {"id": vid, "title": title, "date": e.find("a:published", NS).text,
                    "cat": category(title + " " + summary), "summary": summary}
    eps = sorted(old.values(), key=lambda x: x["date"], reverse=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(eps, f, ensure_ascii=False, indent=1)
    print(f"{len(eps)} episodes written")

if __name__ == "__main__":
    main()
