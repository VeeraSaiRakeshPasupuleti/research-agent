from langchain_core.messages import HumanMessage
from graph.graph_impl import graph

def research(topic: str):

    response = graph.invoke({
        "messages": [
            HumanMessage(content=topic)
        ]
    })

    return response["messages"][-1].content

# def main():
#     print("Hello from research-agent!")


if __name__ == "__main__":
    topic = input("Enter your research topic: ")

    report = research(topic)

    print("\n===== RESEARCH REPORT =====\n")
    print(report)
