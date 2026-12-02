
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from graph.graph_impl import graph as research_agent

app = FastAPI(
    title="Research Agent API",
    description="AI-powered Web Research Assistant",
    version="1.0.0"
)


class ResearchRequest(BaseModel):
    query: str = Field(
        ...,
        min_length=1,
        max_length=5000
    )


class ResearchResponse(BaseModel):
    query: str
    answer: str


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "Research Agent"
    }


@app.post("/research", response_model=ResearchResponse)
def conduct_research(request: ResearchRequest):

    try:
        result = research_agent.invoke({
            "messages": [
                {
                    "role": "user",
                    "content": request.query
                }
            ]
        })

        final_message = result["messages"][-1]

        return ResearchResponse(
            query=request.query,
            answer=final_message.content
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
