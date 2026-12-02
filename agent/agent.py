from langchain_groq import ChatGroq
from tools.tavily_tool import tools
# Initialize Groq Chat Tool
llm=ChatGroq(model="openai/gpt-oss-120b", temperature=0)

llm_with_tavily=llm.bind_tools(tools)
