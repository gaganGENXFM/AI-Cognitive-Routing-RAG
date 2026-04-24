from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

# Bot personas
bot_personas = {
    "bot_A": "I believe AI and crypto will solve all human problems. I love innovation.",
    "bot_B": "I believe tech is destroying society. I hate big corporations.",
    "bot_C": "I only care about markets, trading, ROI, and finance."
}

embedding = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

vector_db = Chroma.from_texts(
    texts=list(bot_personas.values()),
    embedding=embedding,
    metadatas=[{"bot_id": k} for k in bot_personas.keys()]
)

def route_post_to_bots(post_content, threshold=0.4):
    results = vector_db.similarity_search_with_score(post_content)

    matched = []
    for doc, score in results:
        similarity = 1 - score
        if similarity > threshold:
            matched.append(doc.metadata["bot_id"])

    return matched


if __name__ == "__main__":
    print(route_post_to_bots("AI and crypto will change the future"))