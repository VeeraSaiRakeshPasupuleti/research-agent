from pydantic import BaseModel, Field
from langgraph.graph import MessagesState

class TavilyState(MessagesState):
    query: str = Field(..., description="The query to be sent to the Tavily API.")