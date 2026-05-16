"""
Web search tool for reachy_mini_conversation_app.

Loads TAVILY_API_KEY from the .env file in the app's working directory.
Set REACHY_MINI_EXTERNAL_TOOLS_DIRECTORY to point at this file's parent
directory and AUTOLOAD_EXTERNAL_TOOLS=true so the app picks it up automatically.
"""
import logging
import os
from typing import Any, Dict

from reachy_mini_conversation_app.tools.core_tools import Tool, ToolDependencies

logger = logging.getLogger(__name__)

try:
    from tavily import TavilyClient

    _API_KEY = os.getenv("TAVILY_API_KEY", "")
    if _API_KEY:
        _client: TavilyClient | None = TavilyClient(api_key=_API_KEY)
        TAVILY_AVAILABLE = True
    else:
        _client = None
        TAVILY_AVAILABLE = False
        logger.warning("TAVILY_API_KEY is not set — WebSearch tool disabled")
except ImportError:
    _client = None
    TAVILY_AVAILABLE = False
    logger.warning("tavily-python is not installed — WebSearch tool disabled")


class WebSearch(Tool):
    """Search the web for current, real-time information."""

    name = "web_search"
    description = (
        "Search the web for current, real-time information. "
        "Use this whenever the user asks about live data: current events, "
        "news, weather, prices (e.g. Bitcoin, stocks), sports scores, "
        "or anything that requires up-to-date facts beyond your training data."
    )
    parameters_schema = {
        "type": "object",
        "properties": {
            "query": {
                "type": "string",
                "description": "The search query. Be specific for better results.",
            }
        },
        "required": ["query"],
    }

    async def __call__(self, deps: ToolDependencies, **kwargs: Any) -> Dict[str, Any]:
        query: str = kwargs.get("query", "").strip()

        if not query:
            return {"status": "error", "message": "No search query provided."}

        if not TAVILY_AVAILABLE or _client is None:
            return {
                "status": "error",
                "message": (
                    "Web search unavailable. "
                    "Install tavily-python and set TAVILY_API_KEY in the .env file."
                ),
            }

        logger.info("WebSearch: querying %r", query)
        try:
            response = _client.search(
                query=query,
                max_results=3,
                search_depth="basic",
            )
            results = response.get("results", [])
            if not results:
                return {"status": "success", "answer": "No results found for this query."}

            snippets = []
            for r in results:
                title = r.get("title", "").strip()
                content = r.get("content", "").strip()
                if title and content:
                    snippets.append(f"{title}: {content}")
                elif content:
                    snippets.append(content)

            return {
                "status": "success",
                "answer": "\n\n".join(snippets),
                "query": query,
            }
        except Exception as exc:
            logger.error("WebSearch failed: %s", exc)
            return {"status": "error", "message": f"Search failed: {exc}"}
