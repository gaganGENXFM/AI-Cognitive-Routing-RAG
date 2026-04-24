from langgraph.graph import StateGraph
from dotenv import load_dotenv
import os
from langchain_groq import ChatGroq
import json

# Load API key
load_dotenv()

# ✅ FIXED (model instead of model_name)
llm = ChatGroq(
    api_key=os.getenv("GROQ_API_KEY"),
    model="llama-3.1-8b-instant"
)

# Mock search
def mock_searxng_search(query: str):
    if "AI" in query:
        return ["AI is replacing jobs rapidly"]
    elif "crypto" in query:
        return ["Bitcoin hits new high"]
    return ["Tech industry is evolving fast"]

# Node 1
def decide_search(state):
    persona = state.get("persona", "Tech enthusiast")

    prompt = f"""
You are a bot with persona:
{persona}

Decide a topic to post today.
Only return short topic.
"""

    topic = llm.invoke(prompt).content.strip()

    return {"topic": topic, "query": topic, **state}

# Node 2
def web_search(state):
    results = mock_searxng_search(state["query"])
    return {"search_results": results, **state}

# Node 3
def draft_post(state):
    prompt = f"""
Persona: {state.get('persona')}

Topic: {state.get('topic')}
Context: {state.get('search_results')}

Return STRICT JSON:
{{
  "bot_id": "{state['bot_id']}",
  "topic": "...",
  "post_content": "..."
}}

ONLY JSON.
"""

    response = llm.invoke(prompt).content.strip()

    return json.loads(response)

# Build graph
graph = StateGraph(dict)

graph.add_node("decide", decide_search)
graph.add_node("search", web_search)
graph.add_node("draft", draft_post)

graph.set_entry_point("decide")
graph.add_edge("decide", "search")
graph.add_edge("search", "draft")

app = graph.compile()


if __name__ == "__main__":
    output = app.invoke({
        "bot_id": "bot_A",
        "persona": "AI maximalist"
    })
    print(output)