import requests
from bs4 import BeautifulSoup
import json

def crawl(url):
    try:
        html = requests.get(url, timeout=5).text
        soup = BeautifulSoup(html, "html.parser")
        text = soup.get_text(separator=" ", strip=True)
        return {"url": url, "content": text}
    except:
        return None

# load urls
with open("crawler/urls.txt") as f:
    urls = f.read().splitlines()

output = []

for url in urls:
    print("Crawling:", url)
    data = crawl(url)
    if data:
        output.append(data)

with open("data/crawled.json", "w") as f:
    json.dump(output, f, indent=4)

print("Crawling complete!")

