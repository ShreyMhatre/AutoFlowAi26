from mcp.server.fastmcp import FastMCP
from tavily import TavilyClient
import os

# --- CONFIGURATION ---
# Get your key for free at https://tavily.com
API_KEY = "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" 

# Initialize the MCP Server
mcp = FastMCP("tavily-search")

@mcp.tool()
def web_search(query: str) -> str:
    """
    Performs a web search using the Tavily API to get up-to-date information.
    Use this for questions about current events, news, or specific data.
    """
    try:
        client = TavilyClient(api_key=API_KEY)
        # We use search_depth="basic" for speed, or "advanced" for depth
        response = client.search(query, search_depth="basic")
        
        # Format the results simply for the LLM
        results = []
        for result in response.get("results", []):
            title = result.get("title", "No Title")
            url = result.get("url", "#")
            content = result.get("content", "")[:200] # Limit content length
            results.append(f"- [{title}]({url}): {content}...")
            
        return "\n".join(results) if results else "No results found."

    except Exception as e:
        return f"Search failed: {str(e)}"

if __name__ == "__main__":
    mcp.run(transport="stdio")