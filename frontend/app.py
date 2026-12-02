
import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/research"

st.set_page_config(
    page_title="AI Research Agent",
    page_icon="🔎",
    layout="wide"
)

st.title("🔎 AI Research Agent")
st.caption(
    "Research any topic using AI-powered web search."
)

if "research_history" not in st.session_state:
    st.session_state.research_history = []

# Sidebar
with st.sidebar:
    st.header("Research Assistant")
    st.write("Powered by Groq and Tavily")

    if st.button("Clear Research History"):
        st.session_state.research_history = []
        st.rerun()

# Research input
query = st.text_area(
    "What would you like to research?",
    placeholder="Example: Research the latest developments in Agentic AI...",
    height=120
)

if st.button("Start Research", type="primary"):

    if not query.strip():
        st.warning("Please enter a research query.")

    else:
        with st.spinner("Researching your topic..."):

            try:
                response = requests.post(
                    API_URL,
                    json={"query": query},
                    timeout=180
                )

                response.raise_for_status()

                data = response.json()

                st.session_state.research_history.insert(
                    0, data
                )

            except requests.exceptions.RequestException as e:
                st.error(f"Research failed: {e}")

# Display research results
for item in st.session_state.research_history:

    st.divider()

    st.subheader(item["query"])

    st.markdown(item["answer"])
