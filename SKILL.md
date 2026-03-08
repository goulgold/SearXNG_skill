---
name: searxng
description: Privacy-respecting metasearch using your local SearXNG instance. Search the web, images, news, and more without external API dependencies.
author: SearXNG
version: 0.0.1
homepage: https://searxng.org
triggers:
  - "search for"
  - "search web"
  - "find information"
  - "look up"
metadata: {"clawdbot":{"emoji":"🔍","requires":{"bins":["python3"]}}}
---

# SearXNG Search Skill

Use the local SearXNG metasearch engine to search the web privately. This skill provides access to multiple search engines through a single interface without tracking or external API dependencies.

## Usage

Run the `search.py` script in this directory to perform searches:

```bash
python3 search.py "your search query" [options]
```

## Options

| Option | Description | Example |
|--------|-------------|---------|
| `--url` | SearXNG server URL (default: http://localhost:8888) | `--url http://localhost:8888` |
| `--categories` | Filter by category | `--categories news` |
| `--engines` | Use specific engines | `--engines google,bing` |
| `--language` | Language code | `--language zh-CN` |
| `--pageno` | Page number | `--pageno 2` |
| `--time_range` | Time filter (day/month/year) | `--time_range month` |
| `--safesearch` | Safe search (0/1/2) | `--safesearch 1` |
| `--max_results` | Limit results | `--max_results 5` |
| `--raw` | Output raw JSON | `--raw` |

## Categories

Available categories depend on your SearXNG configuration:
- `general` - Web search (default)
- `images` - Image search
- `news` - News articles
- `videos` - Video content
- `music` - Music and audio
- `files` - File downloads
- `it` - IT/Programming resources
- `science` - Scientific papers
- `social media` - Social media content

## Examples

### Basic web search
```bash
python3 search.py "python programming tutorial"
```

### Search for recent news
```bash
python3 search.py "artificial intelligence" --categories news --time_range month
```

### Image search
```bash
python3 search.py "mountain landscape" --categories images --max_results 10
```

### Search in Chinese
```bash
python3 search.py "人工智能最新进展" --language zh-CN
```

### Use specific search engines
```bash
python3 search.py "site:github.com machine learning" --engines google,bing
```

### Get raw JSON output
```bash
python3 search.py "test query" --raw
```

## Output Format

Results are formatted in markdown for easy reading:

```
## Search Results for: "query"

**Total results:** 5

### 1. Result Title
**URL:** https://example.com
**Source:** google
**Description:** Brief description of the result...

### 2. Another Result
...
```

## Advanced Search Syntax

SearXNG passes queries to search engines, so you can use engine-specific syntax:

- `site:example.com query` - Search within a specific site
- `"exact phrase"` - Match exact phrase
- `term1 OR term2` - Match either term
- `-excluded` - Exclude term from results
- `filetype:pdf query` - Search for specific file types

## Notes

- The SearXNG server must be running at the configured URL
- Default server URL is `http://localhost:8888`
- Results depend on which engines are enabled in your SearXNG configuration
