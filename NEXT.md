Last done: M0 complete. hello.py works, pushed.
Broken: nothing.
Next exact action: M1 session 1, write the first batch of documents.

Last done: synthetic documentation created
Next: parsing and chunking
## Out-of-Scope Corpus Topics (Unanswerable Eval Ground Truth)
The corpus intentionally excludes information on the following topics to serve as negative test cases for refusal evaluation:
1. Customer loyalty points / reward tier programs.
2. Physical brick-and-mortar store locations and opening hours.
3. Plastic physical gift cards (only digital checkout coupons and wallet credits exist).
4. International customs duties and cross-border import taxes (all merchants operate domestically within Brazil).

Last done: parsing, chunking and testing
Next: embedding

Last done: M1 session 3, embeddings for 163 chunks saved to data/processed/embeddings.npy (shape 163x384)
Broken: nothing
Next exact action: M1 session 4, build top-k search function in src/retrieval, then answer with Gemini + citations
Notes: top score in-scope 0.659 vs out-of-scope 0.473 (just two queries, tune the refusal threshold in M2)

Last done: M1 complete (vector_search.py, rag_answer.py, 3 passing unit tests)
Broken: nothing
Next exact action: M2 session 1, create eval/questions.jsonl (start with 10 questions) and eval/run_eval.py

Last done: M2 complete (50-question frozen eval set + 3 logged experiments: active_only, BGE-small, cross-encoder reranker)
Broken: nothing
Next exact action: M3 session 1, load Olist CSV dataset into BigQuery

Last done: M3 complete (Olist data loaded to BigQuery, parameterized SQL queries, working docs/sql/mixed router)
Broken: nothing
Next exact action: M4 session 1, build FastAPI backend (src/api/app.py) and minimal Streamlit UI