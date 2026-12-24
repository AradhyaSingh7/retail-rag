import json
from pathlib import Path
from src.retrieval.vector_search import EMB_PATH, MODEL_NAME, VectorRetriever
from src.retrieval.reranker import CrossEncoderReranker

ROOT=Path(__file__).resolve().parents[1]
QUESTIONS_PATH=ROOT/"eval"/"questions.jsonl"
RESULTS_DIR= ROOT/"eval"/"results"

def load_questions(path:Path= QUESTIONS_PATH)->list[dict]:
    with open(path, "r", encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]

def score_retrieval(retrieved_doc_ids: list[str], expected_doc_ids: list[str])-> tuple[float, float]:
    """Return (recall@k, reciprocal_rank) for one answerable question."""
    expected= set(expected_doc_ids)

    found= expected.intersection(retrieved_doc_ids)
    recall= len(found)/len(expected) if expected else 0.0

    rr=0.0
    for rank, doc_id in enumerate(retrieved_doc_ids, start=1):
        if doc_id in expected:
            rr=1.0/rank
            break

    return recall, rr

def run_eval(
    run_name: str = "baseline",
    top_k: int = 5,
    min_score: float = 0.45,
    active_only: bool=False,
    emb_path: Path = EMB_PATH,
    model_name: str = MODEL_NAME,
    use_reranker: bool= False,
    candidate_k: int=15
) -> dict:
    questions = load_questions()
    retriever = VectorRetriever(emb_path=emb_path, model_name=model_name)
    reranker= CrossEncoderReranker() if use_reranker else None
    recalls, rrs = [], []
    false_refusals = 0
    correct_refusals = 0
    answerable_count = 0
    unanswerable_count = 0
    details = []
    for q in questions:
        fetch_k= candidate_k if reranker else top_k
        hits = retriever.search(q["question"], top_k=fetch_k, active_only=active_only)
        if reranker:
            hits= reranker.rerank(q["question"], hits, top_k= top_k)
        retrieved_ids = [h["doc_id"] for h in hits]
        score_key= "rerank_score" if reranker else "score"
        top_score = hits[0][score_key] if hits else 0.0
        refused = top_score < min_score
        entry = {
            "id": q["id"],
            "category": q["category"],
            "answerable": q["answerable"],
            "top_score": round(top_score, 3),
            "refused": refused,
            "retrieved_doc_ids": retrieved_ids,
        }
        if q["answerable"]:
            answerable_count += 1
            recall, rr = score_retrieval(retrieved_ids, q["expected_doc_ids"])
            recalls.append(recall)
            rrs.append(rr)
            if refused:
                false_refusals += 1
            entry["recall"] = round(recall, 3)
            entry["rr"] = round(rr, 3)
        else:
            unanswerable_count += 1
            if refused:
                correct_refusals += 1
            entry["correct_refusal"] = refused
        details.append(entry)
    summary = {
        "run_name": run_name,
        "top_k": top_k,
        "min_score": min_score,
        "num_questions": len(questions),
        "recall_at_k": round(sum(recalls) / answerable_count, 3),
        "mrr": round(sum(rrs) / answerable_count, 3),
        "correct_refusal_rate": round(correct_refusals / unanswerable_count, 3),
        "false_refusal_rate": round(false_refusals / answerable_count, 3),
        "details": details,
        "active_only": active_only,
    }
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    out_path = RESULTS_DIR / f"{run_name}.json"
    out_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(f"\n=== Eval Run: {run_name} (top_k={top_k}, min_score={min_score}) ===")
    print(f"Recall@{top_k}:           {summary['recall_at_k']:.3f}")
    print(f"MRR:                {summary['mrr']:.3f}")
    print(f"Correct refusal:    {summary['correct_refusal_rate']:.3f}")
    print(f"False refusal:      {summary['false_refusal_rate']:.3f}")
    print(f"Saved detailed results to {out_path}")
    print("\nPer-question breakdown:")
    for d in details:
        if d["answerable"]:
            print(
                f"  {d['id']} [{d['category']:12s}] score={d['top_score']:.3f} "
                f"recall={d['recall']:.2f} rr={d['rr']:.2f} "
                f"top1={d['retrieved_doc_ids'][0]}"
            )
        else:
            print(
                f"  {d['id']} [{d['category']:12s}] score={d['top_score']:.3f} "
                f"refused={d['refused']}"
            )
    return summary
if __name__ == "__main__":
    run_eval(
        run_name="exp3_bge_rerank",
        min_score=0.0,
        active_only=True,
        emb_path=ROOT / "data" / "processed" / "embeddings_bge.npy",
        model_name="BAAI/bge-small-en-v1.5",
        use_reranker=True,
        candidate_k=15,
    )
    

