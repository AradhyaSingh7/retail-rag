from src.answer.rag_answer import RAGPipeline, format_context


class FakeRetriever:
    """Returns canned hits so tests stay fast and never load a model."""

    def __init__(self, hits):
        self.hits = hits

    def search(self, query: str, top_k: int = 5) -> list[dict]:
        return self.hits[:top_k]


def _make_hit(chunk_id="policy-returns-2018::0", score=0.72, superseded_by=None):
    return {
        "chunk_id": chunk_id,
        "doc_id": chunk_id.split("::")[0],
        "title": "Return Policy",
        "effective_date": "2018-03-01",
        "superseded_by": superseded_by,
        "text": "Sale items are final sale.",
        "score": score,
    }


def test_format_context_marks_superseded_policy():
    out = format_context(
        [_make_hit("policy-returns-2016::0", superseded_by="policy-returns-2018")]
    )
    assert "SUPERSEDED BY policy-returns-2018" in out
    assert "[policy-returns-2016::0]" in out


def test_refusal_gate_skips_llm_when_score_is_low(monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "fake-key-for-test")
    rag = RAGPipeline(retriever=FakeRetriever([_make_hit(score=0.30)]), min_score=0.45)

    result = rag.ask("How do loyalty points work?")

    assert result["refused"] is True
    assert result["top_score"] == 0.30
    assert "cannot answer" in result["answer"].lower()