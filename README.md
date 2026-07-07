# dduckgo

One-file DuckDuckGo search. Zero setup. JSON output.

```bash
python dduckgo.py "python programming"
python dduckgo.py "go lang" --limit 5
python dduckgo.py "AI news" --time m --region us-en
```

## Install

No install needed. `requests` + `beautifulsoup4` are required and already present.

## Usage

| Flag | Description |
|------|-------------|
| query | Search query (positional) |
| `-n, --limit` | Number of results (default: 10) |
| `-t, --time` | Time range: `d`/`w`/`m`/`y` |
| `-r, --region` | Region code: `us-en`, `gb-en`, etc. |
| `--json` | Output JSON (default, always) |

## Output

```json
{
  "query": "python programming",
  "results": [
    {
      "title": "Python.org",
      "url": "https://www.python.org/",
      "snippet": "Python is a programming language..."
    }
  ],
  "total": 10,
  "elapsed_seconds": 2.341
}
```

## Architecture

```
dduckgo.py (requests + bs4)
  └── DuckDuckGo HTML scraper (html.duckduckgo.com)
      └── No API key. No server. No Docker.
```

- **~80 lines** of code
- **~80 tokens/call** for CLI output
- Scrapes `html.duckduckgo.com` directly — no HTTP headers required, no account

## Why this over other tools?

| Factor | dduckgo.py | SearXNG | god-search | zero-api-key-web-search |
|--------|-----------|---------|------------|------------------------|
| Lines of code | 80 | 50k+ | 3k+ | 10k+ |
| Setup time | 0s | 60s (Docker) | 10s (npm) | 5s (pip) |
| Docker | No | Yes | No | No |
| Dependencies | 2 (built-in) | 10+ | 50+ | 15+ |
| Token output | ~80 | ~200 | ~80 | ~100 |

Use this when you just need search results quickly with minimal overhead.

## GitHub

<https://github.com/Aswin-Ram-K/dduckgo-search-tools>

## License

MIT
