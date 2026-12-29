"""Search Wikipedia for introductory research sources."""

import html
import json
import re
from urllib.parse import urlencode
from urllib.request import Request, urlopen


def search_wikipedia(query: str, limit: int = 5) -> list[dict]:
    """Return search snippets and URLs. Network errors propagate to the caller."""
    if not query.strip():
        return []
    params = urlencode({
        "action": "query",
        "list": "search",
        "srsearch": query,
        "srlimit": max(1, min(limit, 20)),
        "format": "json",
    })
    request = Request(
        f"https://en.wikipedia.org/w/api.php?{params}",
        headers={"User-Agent": "MarketResearchPrototype/1.0"},
    )
    with urlopen(request, timeout=15) as response:
        data = json.load(response)
    return [
        {
            "id": f"S{index}",
            "title": item["title"],
            "url": f"https://en.wikipedia.org/?curid={item['pageid']}",
            "evidence": html.unescape(re.sub(r"<[^>]+>", "", item["snippet"])),
        }
        for index, item in enumerate(data.get("query", {}).get("search", []), start=1)
    ]
