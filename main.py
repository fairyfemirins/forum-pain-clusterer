#!/usr/bin/env python3
import json
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans
from collections import defaultdict
from hermes_tools import web_search, web_extract

def fetch_posts(query: str, limit: int = 10) -> list[str]:
    """Fetch forum posts using web_search and web_extract."""
    results = web_search(query=query, limit=limit)
    urls = [result["url"] for result in results["data"]["web"]]
    extracted = web_extract(urls=urls)
    return [page["content"] for page in extracted["results"] if not page.get("error")]

def cluster_pain_points(posts: list[str], n_clusters: int = 3) -> dict:
    """Cluster posts by pain points using TF-IDF + K-means."""
    vectorizer = TfidfVectorizer(stop_words="english", max_features=100)
    X = vectorizer.fit_transform(posts)
    kmeans = KMeans(n_clusters=n_clusters, random_state=42)
    kmeans.fit(X)
    clusters = defaultdict(list)
    for i, label in enumerate(kmeans.labels_):
        clusters[label].append(posts[i])
    return {"clusters": clusters, "keywords": vectorizer.get_feature_names_out()}

def generate_report(clusters: dict) -> str:
    """Generate a JSON report with clusters and examples."""
    report = []
    for label, posts in clusters["clusters"].items():
        report.append({
            "cluster_id": label,
            "keywords": [k for k in clusters["keywords"] if k in " ".join(posts).lower()],
            "example_quotes": [re.sub(r"\s+", " ", p)[:200] + "..." for p in posts[:2]],
            "urgency_score": len(posts)  # Proxy for urgency
        })
    return json.dumps(report, indent=2)

if __name__ == "__main__":
    query = input("Enter search query (e.g., 'site:reddit.com/r/SomebodyMakeThis \"I wish there was\"'): ")
    posts = fetch_posts(query)
    clusters = cluster_pain_points(posts)
    report = generate_report(clusters)
    print(report)
    with open("report.json", "w") as f:
        f.write(report)