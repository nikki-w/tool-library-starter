import math

from server.data.tools import tools
from server.llm import embed

def dot_product(a, b):
    total = 0
    for i in range(len(a)):
        total += a[i] * b[i]
    return total


def magnitude(vector):
    return math.sqrt(dot_product(vector, vector))


def cosine_similarity(a, b):
    return dot_product(a, b) / (magnitude(a) * magnitude(b))


def tool_to_text(tool):
    if tool["available"] == True:
        tool_availability = "available"
    else:
        tool_availability = "unavailable"

    return f"""
            {tool["name"]} is a {tool["description"]}. 
            It is part of the {tool["category"]} category and 
            is currently {tool_availability} to loan. 
            Its loan period is {tool["loan_period_days"]} days.
            """


store = []

def build_store():
    store.clear()
    for tool in tools:
        text = tool_to_text(tool)
        vector = embed(text)
        store.append({"tool": tool, "text": text, "vector": vector})


def retrieve(question, k=3):
    query_vector = embed(question)

    scored = []
    for entry in store:
        score = cosine_similarity(query_vector, entry["vector"])
        scored_entry = {**entry, "score": score}
        scored.append(scored_entry)

    scored.sort(key=lambda entry: entry["score"], reverse=True)
    return scored[:k]



