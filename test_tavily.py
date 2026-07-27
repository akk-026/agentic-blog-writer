from dotenv import load_dotenv
import os

from langchain_tavily import TavilySearch

load_dotenv()

print("TAVILY_API_KEY found:", bool(os.getenv("TAVILY_API_KEY")))

tool = TavilySearch(
    max_results=3,
)

result = tool.invoke(
    {
        "query": "What is LangGraph?"
    }
)

print(result)