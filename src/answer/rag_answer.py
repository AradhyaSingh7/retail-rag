import os

from dotenv import load_dotenv
from google import genai
from src.retrieval.vector_search import VectorRetriever

load_dotenv()

MODEL_NAME= "gemini-3.8-flash"
DEFAULT_MIN_SCORE= 0.45

def format_context(hits: list[dict])->str:
    """Format retrieved chunks with metadata so the LLM can cite and resolve conflicts."""
    blocks=[]
    for hit in hits:
        superseded= hit.get("superseded_by")
        status= f"SUPERSEDED BY {superseded}" if superseded else "active"
        header=(
            f"[{hit['chunk_id']}] {hit['title']} "
            f"(effective: {hit['effective_date']}, status:{status}, "
            f"score: {hit['score']:.3f})"
        )
        blocks.append(f"{header}\n{hit['text']}")
    return "\n\n---\n\n".join(blocks)

def build_prompt(question: str, hits: list[dict])->str:
    context= format_context(hits)
    return f"""You are a retail analytics assistant. Answer the user's question using ONLY the provided sources.
Rules:
- Cite every factual claim with the exact chunk ID in square brackets, e.g. [policy-returns-2018::0].
- If two policies conflict, follow the active policy and briefly note that the older one is superseded.
- If the provided sources do not contain enough information to answer the question, say clearly that you cannot answer from the available documents. Do NOT invent facts.
Sources:
{context}
Question: {question}
Answer:"""

class RAGPipeline:
    def __init__(
            self,
            retriever: VectorRetriever | None= None,
            model_name: str= MODEL_NAME,
            min_score: float= DEFAULT_MIN_SCORE,
    ):
        self.retriever= retriever or VectorRetriever()
        self.client= genai.Client(api_key= os.environ["GEMINI_API_KEY"])
        self.model_name= model_name
        self.min_score= min_score

    def ask(self, question: str, top_k: int =5)->dict:
        hits=self.retriever.search(question, top_k= top_k)
        top_score=hits[0]["score"] if hits else 0.0

        if not hits or top_score < self.min_score:
            return {
                "answer": (
                    "I cannot answer this question based on the available documents"
                    f"(best relevance score: {top_score:.3f})."
                ),
                "sources": hits,
                "refused": True,
                "top_score": top_score,
            }
        prompt = build_prompt(question, hits)
        response=self.client.models.generate_content(
            model= self.model_name,
            contents=prompt,
        )
        return {
            "answer": response.text,
            "sources": hits,
            "refused": False, 
            "top_score": top_score,
        }
if __name__ == "__main__":
    rag = RAGPipeline()
    test_questions = [
        "What is the return policy for sale items?",
        "How long do merchants have to ship an order?",
        "How do loyalty points work?",
    ]
    for q in test_questions:
        print(f"\n{'=' * 60}\nQ: {q}")
        result = rag.ask(q)
        print(f"Refused: {result['refused']} | Top score: {result['top_score']:.3f}")
        print(f"A: {result['answer']}")
