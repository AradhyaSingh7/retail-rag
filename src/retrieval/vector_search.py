import json
from pathlib import Path

import numpy as np
from sentence_transformers import SentenceTransformer


ROOT= Path(__file__).resolve().parents[2]
PROCESSED = ROOT / "data" / "processed"
CHUNKS_PATH = PROCESSED / "chunks.jsonl"
EMB_PATH = PROCESSED / "embeddings.npy"
MODEL_NAME = "all-MiniLM-L6-v2"

class VectorRetriever:
    def __init__(
            self,
            chunks_path: Path = CHUNKS_PATH,
            emb_path: Path= EMB_PATH,
            model_name: str= MODEL_NAME, 
    ):
        with open(chunks_path, "r", encoding="utf-8") as f:
            self.chunks = [json.loads(line) for line in f if line.strip()]
        self.embeddings = np.load(emb_path)

        if len(self.chunks)!= len(self.embeddings):
            raise ValueError(
                f"Mismatch:{len(self.chunks)} chunks vs "
                f"{len(self.embeddings)} embeddings. Re-run embed.py."
            )

        self.model = SentenceTransformer(model_name)

    def search(self, query: str, top_k: int=5, active_only: bool= False) -> list[dict]:
        if not query.strip():
            return[]

        q_vec= self.model.encode([query], normalize_embeddings=True)[0]
        scores= self.embeddings@q_vec

        ranked_indices = np.argsort(scores)[::-1]

        results=[]
        for idx in ranked_indices:
            chunk=self.chunks[idx]
            if active_only and chunk.get("superseded_by"):
                continue
            results.append({**chunk, "score": float(scores[idx])})
            if len(results)>= top_k:
                break
        return results

if __name__ == "__main__":
        retriever = VectorRetriever()
        test_queries = [
            "What is the return policy for sale items?",
            "How long do merchants have to ship an order?",
            "How do loyalty points work?",
        ]
        for q in test_queries:
            print(f"\nQuery: {q}")
            for hit in retriever.search(q, top_k=3):
                print(
                    f"  score={hit['score']:.3f} | {hit['chunk_id']} | "
                    f"{hit['text'][:90]}..."
                )
