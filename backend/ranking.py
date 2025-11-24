def rank_results(query, results):
    # simple relevance ranking
    ranked = sorted(
        results,
        key=lambda x: x["content"].lower().count(query.lower()),
        reverse=True
    )
    return ranked[:20]   # return top 20 results

