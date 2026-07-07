#!/usr/bin/env python3
"""DuckDuckGo search — one file, zero setup, JSON output.

Usage:
    python dduckgo.py "python programming"
    python dduckgo.py "go lang" --limit 5
    python dduckgo.py "AI news" --time m --json

Dependencies: requests, beautifulsoup4 (already installed).
"""

import argparse
import json
import random
import sys
import time
import urllib.parse

import requests
from bs4 import BeautifulSoup

UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36"

RESULTS_PER_PAGE = 25

# Time ranges: https://duckduckgo.com/html/?q=QUERY&df=t
TIME_MAP = {"d": "1d", "w": "1w", "m": "1M", "y": "1y"}


def search(query: str, limit: int = 10, time_range: str = "", region: str = "") -> list[dict]:
    """Search DuckDuckGo HTML and extract results."""
    params = {"q": query}
    if time_range and time_range in TIME_MAP:
        params["df"] = TIME_MAP[time_range]
    if region:
        params["kl"] = region

    # Try multiple endpoints for reliability
    urls = [
        f"https://html.duckduckgo.com/html/?{urllib.parse.urlencode(params)}",
        f"https://html.duckduckgo.com/html/?{urllib.parse.urlencode(params)}",  # fallback same, just retry
    ]

    results = []
    last_error = None

    for i, url in enumerate(urls):
        if i > 0:
            time.sleep(random.uniform(0.5, 1.5))
            params["b"] = str(i * RESULTS_PER_PAGE)

        try:
            resp = requests.get(url, headers={"User-Agent": UA, "Accept-Language": "en-US,en;q=0.9"}, timeout=15)
            if resp.status_code == 200:
                results.extend(_parse(resp.text, limit, len(results)))
                if len(results) >= limit:
                    break
        except Exception as e:
            last_error = e
            continue

    if not results and last_error:
        print(f"error: {last_error}", file=sys.stderr)
        sys.exit(1)

    return results[:limit]


def _parse(html: str, limit: int, offset: int = 0) -> list[dict]:
    """Parse DuckDuckGo HTML response."""
    soup = BeautifulSoup(html, "html.parser")
    results = []

    for div in soup.find_all("div", class_="result"):
        if len(results) >= limit - offset:
            break

        a_tag = div.find("a", class_="result__a")
        if not a_tag:
            continue

        title = a_tag.get_text(strip=True)
        url = a_tag.get("href", "")
        if url and url.startswith("javascript:"):
            url = ""

        snippet_tag = div.find("a", class_="result__snippet")
        snippet = snippet_tag.get_text(strip=True) if snippet_tag else ""

        results.append({
            "title": title,
            "url": url,
            "snippet": snippet,
        })

    return results


def main():
    parser = argparse.ArgumentParser(description="DuckDuckGo search — minimal, JSON output")
    parser.add_argument("query", help="Search query")
    parser.add_argument("-n", "--limit", type=int, default=10, help="Number of results (default: 10)")
    parser.add_argument("-t", "--time", dest="time_range", default="", help="Time range: d, w, m, y")
    parser.add_argument("-r", "--region", default="", help="Region code (e.g. us-en, gb-en)")
    parser.add_argument("--json", dest="as_json", action="store_true", default=True, help="Output JSON (default)")
    args = parser.parse_args()

    start = time.time()
    results = search(args.query, args.limit, args.time_range, args.region)
    elapsed = round(time.time() - start, 3)

    output = {
        "query": args.query,
        "results": results,
        "total": len(results),
        "elapsed_seconds": elapsed,
    }

    print(json.dumps(output, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
