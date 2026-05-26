# Forum Pain Point Clusterer

Autonomously cluster real user pain points from public forums (Reddit, HN, IndieHackers).

## Problem
Founders and product teams spend hours manually reading forums to identify user pain points. This tool automates the process by:
- Scraping recent forum posts matching a query.
- Clustering pain points using TF-IDF + K-means.
- Generating a JSON report with clusters, keywords, and urgency scores.

## Usage
```bash
python3 main.py
```
Enter a search query (e.g., `site:reddit.com/r/SomebodyMakeThis "I wish there was"`).

## Output
```json
[
  {
    "cluster_id": 0,
    "keywords": ["time", "wasted", "automate"],
    "example_quotes": ["I wish there was a tool to automate my daily standup updates..."],
    "urgency_score": 2
  }
]
```

## Technical Architecture
1. **Scraping**: `web_search` + `web_extract` (Hermes tools).
2. **Clustering**: TF-IDF + K-means (scikit-learn).
3. **Output**: JSON report with clusters and urgency scores.

## License
MIT