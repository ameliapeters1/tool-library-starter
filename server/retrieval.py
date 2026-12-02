import math

from .llm import embed
from .data.tools import tools

def dot_product(a,b):
    total = 0
    for i in range(len(a)):
        total += a[i] * b[i]
    return total

def magnitude(vector):
    return math.sqrt(dot_product(vector, vector))

def cosine_similarity(a, b):
    return dot_product(a, b) / (magnitude(a) * magnitude(b))

def tool_to_text(tool):
    return (
        f"id: {tool['id']}, "
        f"tool: {tool['name']}, "
        f"category: {tool['category']}, "
        f"description: {tool['description']}, "
        f"loan period: {tool['loan_period_days']} days, "
        f"available: {'yes' if tool['available'] else 'no'}"
    )

rototiller = embed("rototiller")
full_rototiller = embed(tool_to_text({"id": 15, "name": "Rototiller", "category": "garden", "description": "Petrol rototiller for breaking up soil before planting. Requires some experience to operate safely.", "loan_period_days": 3, "available": False}))
question = embed("something to dig up my vegetable patch")

print(cosine_similarity(rototiller, question))
print(cosine_similarity(full_rototiller, question))

print(tool_to_text({"id": 15, "name": "Rototiller", "category": "garden", "description": "Petrol rototiller for breaking up soil before planting. Requires some experience to operate safely.", "loan_period_days": 3, "available": False}))

store = []
def build_store():
    store.clear()

    for tool in tools:
        text = tool_to_text(tool)
        vector = embed(text)
        store.append({"item": tool, "text": text, "vector": vector})