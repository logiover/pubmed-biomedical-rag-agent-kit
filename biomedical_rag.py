import os
from logiover import RapidApiClient

client = RapidApiClient(api_key=os.environ["RAPIDAPI_KEY"])

if __name__ == "__main__":
    results = client.pubmed_search("semaglutide cardiovascular outcomes", open_access_only=True, limit=5)
    for paper in results.get("articles", []):
        print(f"PMID {paper.get('pmid')}: {paper.get('title')} (cited by {paper.get('cited_by_count')})")
