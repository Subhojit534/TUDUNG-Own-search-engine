import json
from ranking import rank_results

def perform_search(query):
    query = query.lower()

    with open("data/index.json", "r") as f:
        index = json.load(f)

    results = []
    for item in index:
        if query in item["content"].lower():
            results.append(item)

    ranked = rank_results(query, results)
    return ranked

