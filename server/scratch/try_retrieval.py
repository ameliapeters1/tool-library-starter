import sys
from retrieval import build_store, retrieve

def try_retrieval():
    build_store()

    for question in sys.argv[1:]:
        results = retrieve(question)
        print(results[0]["item"]["name"], results[0]["score"], "|", results[1]["item"]["name"], results[1]["score"], "|", results[2]["item"]["name"], results[2]["score"])

try_retrieval()