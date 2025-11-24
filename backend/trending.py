import json

def update_trending(term):
    with open("data/trending.json", "r") as f:
        data = json.load(f)

    if term in data:
        data[term] += 1
    else:
        data[term] = 1

    with open("data/trending.json", "w") as f:
        json.dump(data, f, indent=4)

def get_trending():
    with open("data/trending.json", "r") as f:
        data = json.load(f)

    sorted_terms = sorted(data.items(), key=lambda x: x[1], reverse=True)
    return [term[0] for term in sorted_terms[:10]]

