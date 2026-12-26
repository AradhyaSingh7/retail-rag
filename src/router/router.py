import json
import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types

from src.answer.rag_answer import format_context
from src.retrieval.reranker import CrossEncoderReranker
from src.retrieval.vector_search import VectorRetriever
from src.sql.queries import RetailSQLClient

load_dotenv()

ROOT = Path(__file__).resolve().parents[2]
MODEL_NAME = "gemini-3.8-flash"
BGE_EMB_PATH = ROOT / "data" / "processed" / "embeddings_bge.npy"
BGE_MODEL = "BAAI/bge-small-en-v1.5"
DEFAULT_RERANK_MIN_SCORE = 0.0

ROUTER_PROMPT = """Classify this retail analytics question into exactly one JSON object:
{{"route": "docs" | "sql" | "mixed", "sql_query": "top_categories_by_revenue" | "sales_by_state" | "monthly_sales_trend" | "late_deliveries_by_state" | "none"}}

Guidelines:
- "docs": policies, warranties, returns, FAQs, shipping rules, logistics manuals, or out-of-scope policy questions (loyalty points, physical stores, plastic gift cards, customs duties). Set sql_query to "none".
- "sql": numeric rankings, totals, counts, revenue, monthly trends, or late-delivery statistics from sales data.
- "mixed": asks for BOTH numbers from the data AND explanations/policies/reasons from documents.

Question: {question}"""


class RetailAssistant:
    def __init__(
        self,
        retriever: VectorRetriever | None = None,
        reranker: CrossEncoderReranker | None = None,
        sql_client: RetailSQLClient | None = None,
        model_name: str = MODEL_NAME,
        min_rerank_score: float = DEFAULT_RERANK_MIN_SCORE,
    ):
        self.retriever = retriever or VectorRetriever(
            emb_path=BGE_EMB_PATH, model_name=BGE_MODEL
        )
        self.reranker = reranker or CrossEncoderReranker()
        self.sql_client = sql_client or RetailSQLClient()
        self.client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
        self.model_name = model_name
        self.min_rerank_score = min_rerank_score

    def classify_route(self, question: str) -> dict:
        response = self.client.models.generate_content(
            model=self.model_name,
            contents=ROUTER_PROMPT.format(question=question),
            config=types.GenerateContentConfig(
                response_mime_type="application/json"
            ),
        )
        decision = json.loads(response.text)
        return {
            "route": decision.get("route", "docs"),
            "sql_query": decision.get("sql_query", "none"),
        }

    def _run_sql(self, query_name: str) -> dict | None:
        dispatch = {
            "top_categories_by_revenue": self.sql_client.top_categories_by_revenue,
            "sales_by_state": self.sql_client.sales_by_state,
            "monthly_sales_trend": self.sql_client.monthly_sales_trend,
            "late_deliveries_by_state": self.sql_client.late_deliveries_by_state,
        }
        fn = dispatch.get(query_name)
        return fn() if fn else None

    def _run_docs(self, question: str, top_k: int = 5) -> tuple[list[dict], bool]:
        candidates = self.retriever.search(question, top_k=15, active_only=True)
        hits = self.reranker.rerank(question, candidates, top_k=top_k)
        top_score = hits[0]["rerank_score"] if hits else -999.0
        refused = not hits or top_score < self.min_rerank_score
        return hits, refused

    def ask(self, question: str) -> dict:
        decision = self.classify_route(question)
        route = decision["route"]
        sql_query = decision["sql_query"]

        sql_result = None
        doc_hits = []
        refused = False

        if route in ("sql", "mixed"):
            sql_result = self._run_sql(sql_query)

        if route in ("docs", "mixed"):
            doc_hits, doc_refused = self._run_docs(question)
            if route == "docs" and doc_refused:
                return {
                    "route": route,
                    "answer": "I cannot answer this question based on the available documents.",
                    "sql": None,
                    "rows": [],
                    "sources": doc_hits,
                    "refused": True,
                }
            refused = doc_refused

        # Build combined synthesis prompt
        sections = []
        if sql_result:
            sections.append(
                f"SQL Results ({sql_query}):\n{json.dumps(sql_result['rows'], indent=2)}"
            )
        if doc_hits:
            sections.append(f"Document Sources:\n{format_context(doc_hits)}")

        prompt = f"""You are a retail analytics assistant. Answer the question using ONLY the evidence below.
- If using numbers from SQL Results, report them accurately without changing them.
- If using facts from Document Sources, cite [chunk_id].
- If the evidence does not answer the question, say so honestly.

{chr(10).join(sections)}

Question: {question}
Answer:"""

        response = self.client.models.generate_content(
            model=self.model_name, contents=prompt
        )
        return {
            "route": route,
            "answer": response.text,
            "sql": sql_result["sql"] if sql_result else None,
            "rows": sql_result["rows"] if sql_result else [],
            "sources": doc_hits,
            "refused": refused if route == "docs" else False,
        }


if __name__ == "__main__":
    assistant = RetailAssistant()
    test_questions = [
        "What is the return policy for sale items?",
        "What are the top 5 product categories by revenue?",
        "Which states have the highest late delivery rates, and what logistics rules explain delays there?",
        "How do loyalty points work?",
    ]
    for q in test_questions:
        print(f"\n{'=' * 65}\nQ: {q}")
        res = assistant.ask(q)
        print(f"Route: {res['route']} | Refused: {res['refused']}")
        if res["sql"]:
            print(f"SQL used:\n{res['sql']}")
        print(f"A: {res['answer']}")