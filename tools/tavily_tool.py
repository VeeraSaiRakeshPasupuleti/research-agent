
from langchain_tavily import TavilySearch
from langchain.tools import tool
# Initialize Tavily Search Tool
from pydantic import BaseModel, Field
from dotenv import load_dotenv

load_dotenv()
web_search_tool = TavilySearch(
    max_results=3,
    search_depth="basic",
    include_answer=False,
    include_raw_content=False
)

class WebSearchInput(BaseModel):
    query: str = Field(
        description="The research topic to search on the web"
    )

def process_tavily_response(response):

    results = []

    for item in response.get("results", [])[:3]:

        results.append({
            "title": item.get("title", ""),
            "url": item.get("url", ""),
            "content": item.get("content", "")[:400]
        })
        print("Result: ",results[-1])
    return results

@tool(args_schema=WebSearchInput, return_direct=True)
def web_search(query: str) -> str:
    """Search the web for research information."""

    response = web_search_tool.invoke({
        "query": query
    })

    limited_results = process_tavily_response(response)
    print("Limited Results: ", limited_results)
    return str(limited_results)

tools=[web_search]