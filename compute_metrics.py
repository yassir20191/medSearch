import csv
import math

from collections import defaultdict


JUDGED_PATH = "retrieval_results_for_judging.csv"


def load_judgments():

    queries = defaultdict(list)

    with open(JUDGED_PATH, "r", encoding="utf-8") as f:

        reader = csv.DictReader(f)

        for row in reader:

            rel = row.get("relevance", "").strip()

            if rel == "":
                continue

            queries[row["query"]].append({
                "rank": int(row["rank"]),
                "pmid": row["pmid"],
                "relevance": int(rel),
            })

    return queries


def precision_at_k(results, k=10):

    top_k = [r for r in results if r["rank"] <= k]

    if not top_k:
        return 0.0

    relevant = sum(1 for r in top_k if r["relevance"] > 0)

    return relevant / k


def average_precision(results):

    sorted_results = sorted(results, key=lambda r: r["rank"])

    relevant_count = 0
    precision_sum = 0.0

    for i, r in enumerate(sorted_results, start=1):

        if r["relevance"] > 0:
            relevant_count += 1
            precision_sum += relevant_count / i

    if relevant_count == 0:
        return 0.0

    return precision_sum / relevant_count


def dcg_at_k(results, k=10):

    sorted_results = sorted(results, key=lambda r: r["rank"])[:k]

    dcg = 0.0

    for i, r in enumerate(sorted_results, start=1):

        dcg += r["relevance"] / math.log2(i + 1)

    return dcg


def ndcg_at_k(results, k=10):

    dcg = dcg_at_k(results, k)

    ideal = sorted(results, key=lambda r: r["relevance"], reverse=True)

    for i, r in enumerate(ideal):
        ideal[i] = {**r, "rank": i + 1}

    idcg = dcg_at_k(ideal, k)

    if idcg == 0:
        return 0.0

    return dcg / idcg


def compute_all_metrics():

    queries = load_judgments()

    if not queries:
        print("No judged results found. Fill in the 'relevance' column first.")
        return

    all_p10 = []
    all_ap = []
    all_ndcg = []

    print("\nPer-query metrics:")
    print("=" * 80)

    for query, results in queries.items():

        p10 = precision_at_k(results, k=10)
        ap = average_precision(results)
        ndcg = ndcg_at_k(results, k=10)

        all_p10.append(p10)
        all_ap.append(ap)
        all_ndcg.append(ndcg)

        print(f"\nQuery: {query}")
        print(f"  Precision@10: {p10:.4f}")
        print(f"  AP:           {ap:.4f}")
        print(f"  NDCG@10:      {ndcg:.4f}")

    print("\n" + "=" * 80)
    print("\nAggregated metrics:")
    print(f"  Mean Precision@10: {sum(all_p10) / len(all_p10):.4f}")
    print(f"  MAP:               {sum(all_ap) / len(all_ap):.4f}")
    print(f"  Mean NDCG@10:      {sum(all_ndcg) / len(all_ndcg):.4f}")


if __name__ == "__main__":
    compute_all_metrics()
