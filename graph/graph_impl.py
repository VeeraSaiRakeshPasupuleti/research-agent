from langgraph.graph import StateGraph,START,END

from graph.graph_state import TavilyState
from agent.agent import llm_with_tavily
from langgraph.prebuilt import tools_condition, ToolNode
from tools.tavily_tool import tools
from langchain_core.messages import (
    SystemMessage,
    HumanMessage
)

def agent_node(state:TavilyState):
    system_message = SystemMessage(
        content="""
        You are a helpful AI assistant.

        You have access to a web_search tool.

        When using web_search:
        - Always provide the required query parameter.
        - The query must contain the actual search terms.
        - Never call web_search with empty arguments.
        - Use web search when current information is required.
        """
    )

    response = llm_with_tavily.invoke(
        [system_message] + state["messages"]
    )

    return {"messages": [response]}


workflow=StateGraph(TavilyState)
workflow.add_node("tavily_search", agent_node)
workflow.add_node("tools",ToolNode(tools))

workflow.add_edge(START, "tavily_search")
workflow.add_conditional_edges("tavily_search",tools_condition)
workflow.add_edge("tools","tavily_search")

graph=workflow.compile()