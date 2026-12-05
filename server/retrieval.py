import math
import os

from llm import embed
from data.tools import tools
from data.poisoned_tools import poisoned_tools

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
    status = "Available now." if tool["available"] else "Currently out on loan."
    return (
        f"{tool['name']} ({tool['category']}): "
        f"{tool['description']} "
        f"Loan period: {tool['loan_period_days']} days. "
        f"{status}"
    )


def tool_to_context(tool):
    return f"- {tool_to_text(tool)}"


store = []
def build_store():
    extra = poisoned_tools if os.getenv("INJECTION_TEST") == "on" else []
    store.clear()

    for tool in [*tools, *extra]:
        text = tool_to_text(tool)
        vector = embed(text)
        store.append({"tool": tool, "text": text, "vector": vector})

def retrieve(question, k=3):
    question_vector = embed(question)

    scores = []
    for tool in store:
        score = cosine_similarity(question_vector, tool["vector"])
        scores.append({ **tool, "score": score})

    scores.sort(key=lambda x: x["score"], reverse=True)
    return scores[:k]