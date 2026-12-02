# AI Research Agent

An AI-powered research assistant that searches the web and generates a structured answer for a user's topic. The agent uses **Groq** for language model responses and **Tavily** for live web search, with an optional Streamlit interface and FastAPI backend.

## Features

- Searches the web for current information
- Uses an agent workflow to decide when web search is required
- Generates concise, well-structured research reports
- Provides a simple Streamlit web interface
- Exposes research through a FastAPI endpoint
- Supports command-line usage

## Sample Output

![Research Agent sample output](assets/sample-output.png)

The sample shows a Streamlit page where a user enters a research topic and receives a formatted report in the browser.

## Tech Stack

- Python 3.12+
- LangChain
- LangGraph
- Groq
- Tavily Search
- FastAPI
- Streamlit

## Project Structure

```text
research-agent/
├── agent/
│   └── agent.py          # Groq model and tool configuration
├── api/
│   └── main.py           # FastAPI research API
├── frontend/
│   └── app.py            # Streamlit web interface
├── graph/
│   ├── graph_impl.py     # LangGraph agent workflow
│   └── graph_state.py    # Agent state definition
├── tools/
│   └── tavily_tool.py    # Tavily web-search tool
├── main.py               # Command-line entry point
├── pyproject.toml
└── requirements.txt
```

## Prerequisites

- Python 3.12 or later
- A Groq API key
- A Tavily API key

## Installation

Clone the repository and enter the project directory:

```bash
git clone <repository-url>
cd research-agent
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
```

Do not commit the `.env` file or expose your API keys.

## Running the Agent

### Option 1: Streamlit Web Interface

Start the API server:

```bash
uvicorn api.main:app --reload
```

In a second terminal, start the Streamlit application:

```bash
streamlit run frontend/app.py
```

Open the URL printed by Streamlit, usually `http://localhost:8501`.

### Option 2: Command Line

```bash
python main.py
```

Enter your research topic when prompted.

## API

The FastAPI server runs at `http://127.0.0.1:8000` by default.

### Health Check

```http
GET /health
```

Example response:

```json
{
  "status": "healthy",
  "application": "Research Agent"
}
```

### Research

```http
POST /research
Content-Type: application/json
```

Request:

```json
{
  "query": "What are the latest advancements in Agentic AI?"
}
```

Response:

```json
{
  "query": "What are the latest advancements in Agentic AI?",
  "answer": "Generated research report"
}
```

Interactive API documentation is available at `http://127.0.0.1:8000/docs`.

## How It Works

1. The user submits a research topic.
2. LangGraph sends the topic to a Groq language model.
3. The model may invoke the Tavily web-search tool.
4. Search results are processed and added to the conversation.
5. The model produces a final response for the UI or API.