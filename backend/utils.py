import json

# read links
links = json.load(open("data/links.json"))

# read crawled data
try:
    crawled = json.load(open("data/crawled.json"))
except:
    crawled = []

combined = []

for item in links:
    combined.append({
        "url": item["url"],
        "content": item["content"]
    })

for item in crawled:
    combined.append({
        "url": item["url"],
        "content": item["content"]
    })

json.dump(combined, open("data/index.json", "w"), indent=4)

print("Index built successfully! Total entries:", len(combined))

