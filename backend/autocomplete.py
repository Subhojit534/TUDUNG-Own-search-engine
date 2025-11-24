import json

def get_suggestions(query):
    query = query.lower()

    with open("data/links.json", "r") as f:
        links = json.load(f)

    suggestions = []
    for item in links:
        if item["name"].lower().startswith(query):
            suggestions.append(item["name"])

    return suggestions[:5]  # return top 5

