from sentence_transformers import CrossEncoder


RERANKER_MODEL= "cross-encoder/ms-marco-MiniLM-L-6-v2"

class CrossEncoderReranker:
    def __init__(self, model_name: str= RERANKER_MODEL):
        self.model= CrossEncoder(model_name)

    def rerank(self, query:str, hits: list[dict], top_k: int=5)->list[dict]:
        if not hits:
            return []

        pairs= [(query, h["text"]) for h in hits]
        rerank_scores= self.model.predict(pairs)

        scored=[
            {**hit, "rerank_score": float(score)}
            for hit, score in zip(hits, rerank_scores)
        ]
        scored.sort(key=lambda h: h["rerank_score"], reverse=True)
        return scored[:top_k]
    
        
