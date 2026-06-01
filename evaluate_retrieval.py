import csv
import os

from search import search


QUERIES = [
    "shortness of breath",
    "persistent cough wheezing",
    "pulmonary fibrosis chest tightness",
    "asthma exacerbation",
    "chronic obstructive pulmonary disease",
    "lung infection fever",
    "bronchitis sputum production",
    "pneumonia difficulty breathing",
    "tuberculosis weight loss",
    "sleep apnea snoring fatigue",
]

TOP_K = 10

OUTPUT_PATH = "retrieval_results_for_judging.csv"


def generate_results():

    rows = []

    for query in QUERIES:

        results = search(query, top_k=TOP_K)

        for rank, r in enumerate(results, start=1):

            rows.append({
                "query": query,
                "rank": rank,
                "pmid": r["pmid"],
                "score": round(r["score"], 4),
                "title": r["title"],
                "abstract_preview": r["abstract"][:300],
                "relevance": ""
            })

    with open(OUTPUT_PATH, "w", newline="", encoding="utf-8") as f:

        writer = csv.DictWriter(f, fieldnames=[
            "query", "rank", "pmid", "score",
            "title", "abstract_preview", "relevance"
        ])

        writer.writeheader()
        writer.writerows(rows)

    print(f"Wrote {len(rows)} rows to {OUTPUT_PATH}")
    print("Fill in the 'relevance' column: 0 = not relevant, 1 = somewhat, 2 = highly relevant")


if __name__ == "__main__":
    generate_results()
