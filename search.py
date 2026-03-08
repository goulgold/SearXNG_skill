#!/usr/bin/env python3
"""
SearXNG Search CLI - Query your local SearXNG instance from the command line.
Output is formatted for LLM consumption.
"""

import argparse
import json
import sys
import urllib.error
import urllib.parse
import urllib.request


def search(
    query: str,
    base_url: str = "http://localhost:8888",
    categories: str | None = None,
    engines: str | None = None,
    language: str = "en",
    pageno: int = 1,
    time_range: str | None = None,
    safesearch: int = 0,
    max_results: int | None = None,
) -> dict:
    """Query SearXNG and return results as dict."""
    params = {
        "q": query,
        "format": "json",
        "language": language,
        "pageno": pageno,
        "safesearch": safesearch,
    }

    if categories:
        params["categories"] = categories
    if engines:
        params["engines"] = engines
    if time_range:
        params["time_range"] = time_range

    url = f"{base_url}/search?{urllib.parse.urlencode(params)}"

    try:
        req = urllib.request.Request(url, headers={"User-Agent": "SearXNG-CLI/1.0"})
        with urllib.request.urlopen(req, timeout=30) as response:
            data = json.loads(response.read().decode("utf-8"))
    except urllib.error.URLError as e:
        return {"error": f"Connection failed: {e.reason}", "results": []}
    except urllib.error.HTTPError as e:
        return {"error": f"HTTP {e.code}: {e.reason}", "results": []}
    except json.JSONDecodeError:
        return {"error": "Invalid JSON response from server", "results": []}

    # Limit results if requested
    if max_results and "results" in data:
        data["results"] = data["results"][:max_results]

    return data


def format_results(data: dict, query: str) -> str:
    """Format search results as markdown for LLM consumption."""
    lines = []

    if "error" in data:
        lines.append(f"## Search Error\n\n{data['error']}")
        return "\n".join(lines)

    results = data.get("results", [])

    lines.append(f"## Search Results for: \"{query}\"\n")
    lines.append(f"**Total results:** {len(results)}")

    if not results:
        lines.append("\nNo results found.")
        return "\n".join(lines)

    lines.append("")

    for i, result in enumerate(results, 1):
        title = result.get("title", "No title")
        url = result.get("url", "")
        content = result.get("content", "No description available.")
        engine = result.get("engine", "unknown")

        lines.append(f"### {i}. {title}")
        lines.append(f"**URL:** {url}")
        lines.append(f"**Source:** {engine}")

        # Handle image results
        if result.get("img_src"):
            lines.append(f"**Image:** {result['img_src']}")
        if result.get("thumbnail_src"):
            lines.append(f"**Thumbnail:** {result['thumbnail_src']}")

        # Handle published date if available
        if result.get("publishedDate"):
            lines.append(f"**Published:** {result['publishedDate']}")

        lines.append(f"**Description:** {content}")
        lines.append("")

    # Add suggestions if available
    suggestions = data.get("suggestions", [])
    if suggestions:
        lines.append("---")
        lines.append(f"**Related searches:** {', '.join(suggestions)}")

    # Add infoboxes if available
    infoboxes = data.get("infoboxes", [])
    for infobox in infoboxes:
        lines.append("\n---")
        lines.append(f"### Infobox: {infobox.get('infobox', 'Info')}")
        if infobox.get("content"):
            lines.append(infobox["content"])
        if infobox.get("urls"):
            lines.append("**Links:**")
            for link in infobox["urls"]:
                lines.append(f"- [{link.get('title', 'Link')}]({link.get('url', '')})")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(
        description="Search using your local SearXNG instance.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s "python programming"
  %(prog)s "latest news" --categories news
  %(prog)s "cute cats" --categories images
  %(prog)s "AI research" --engines google,bing
  %(prog)s "tech news" --time_range month
  %(prog)s "人工智能" --language zh-CN
  %(prog)s "apple" --max_results 5
        """,
    )

    parser.add_argument("query", help="Search query string")
    parser.add_argument(
        "--url",
        default="http://localhost:8888",
        help="SearXNG server URL (default: http://localhost:8888)",
    )
    parser.add_argument(
        "--categories",
        help="Comma-separated categories: general, images, news, videos, music, files, it, science, social media",
    )
    parser.add_argument(
        "--engines",
        help="Comma-separated list of specific engines to use",
    )
    parser.add_argument(
        "--language",
        default="en",
        help="Language code (default: en). Examples: zh-CN, de, fr",
    )
    parser.add_argument(
        "--pageno",
        type=int,
        default=1,
        help="Page number for pagination (default: 1)",
    )
    parser.add_argument(
        "--time_range",
        choices=["day", "month", "year"],
        help="Filter results by time range",
    )
    parser.add_argument(
        "--safesearch",
        type=int,
        choices=[0, 1, 2],
        default=0,
        help="Safe search level: 0=off, 1=moderate, 2=strict (default: 0)",
    )
    parser.add_argument(
        "--max_results",
        type=int,
        help="Maximum number of results to return",
    )
    parser.add_argument(
        "--raw",
        action="store_true",
        help="Output raw JSON instead of formatted markdown",
    )

    args = parser.parse_args()

    data = search(
        query=args.query,
        base_url=args.url,
        categories=args.categories,
        engines=args.engines,
        language=args.language,
        pageno=args.pageno,
        time_range=args.time_range,
        safesearch=args.safesearch,
        max_results=args.max_results,
    )

    if args.raw:
        print(json.dumps(data, indent=2, ensure_ascii=False))
    else:
        print(format_results(data, args.query))


if __name__ == "__main__":
    main()
