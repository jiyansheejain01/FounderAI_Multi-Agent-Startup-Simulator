"""
web_search.py
-------------
Web search tool for agents that need real-world market data.
Uses DuckDuckGo (free, no API key needed).
"""

from duckduckgo_search import DDGS


def web_search(query: str, max_results: int = 5) -> list[dict]:
    """
    Search the web and return a list of results.
    Each result: {"title": str, "url": str, "snippet": str}
    """
    results = []
    try:
        with DDGS() as ddgs:
            for r in ddgs.text(query, max_results=max_results):
                results.append({
                    "title":   r.get("title", ""),
                    "url":     r.get("href", ""),
                    "snippet": r.get("body", ""),
                })
    except Exception as e:
        results.append({"title": "Search failed", "url": "", "snippet": str(e)})
    return results


def search_market_data(product: str) -> str:
    """
    Search for market size and competitor data for a product.
    Returns a formatted string the agent can read.
    """
    results = web_search(f"{product} market size TAM 2024 startup competitors")
    if not results:
        return "No market data found."
    formatted = []
    for r in results[:3]:
        formatted.append(f"• {r['title']}: {r['snippet'][:200]}")
    return "\n".join(formatted)


def search_competitors(product: str) -> str:
    """Find existing competitors for a product idea."""
    results = web_search(f"{product} competitors alternatives startups")
    if not results:
        return "No competitor data found."
    formatted = [f"• {r['title']}: {r['snippet'][:150]}" for r in results[:3]]
    return "\n".join(formatted)