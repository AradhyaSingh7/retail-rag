# Retail Analytics RAG Assistant

A hybrid retail analytics assistant that answers natural-language business questions by combining **document RAG** (policies, FAQs, logistics manuals) with **structured analytics in Google BigQuery** (Olist Brazilian E-Commerce). Every response surfaces its evidence: chunk-level citations for document claims, and the exact SQL query and rows for quantitative answers.

- **Document questions** → retrieved via two-stage search (`BGE-small` + cross-encoder reranking) with inline `[chunk_id]` citations and metadata-aware conflict handling.
- **Data questions** → answered via allowlisted, parameterized BigQuery SQL (deterministic aggregations; no LLM arithmetic).
- **Mixed questions** → routed across both engines and synthesized into one grounded answer.
- **Out-of-scope questions** → explicitly refused when evidence falls below the relevance threshold.

![CI](https://github.com/<your-username>/<your-repo>/actions/workflows/ci.yml/badge.svg)

## Architecture

```text
User Question
     │
     ▼
[ Query Router (Gemini structured JSON output) ]
  ├── docs  ──► BGE-small top-15 (active_only) ──► Cross-Encoder rerank top-5 ──► Refusal gate
  ├── sql   ──► Allowlisted parameterized SQL  ──► BigQuery (Olist tables)
  └── mixed ──► Executes both paths
     │
     ▼
[ Answer Synthesis (Gemini) ]
  inline [chunk_id] citations + visible SQL + exact result rows
     │
     ▼
FastAPI (/health, /ask) ◄── Streamlit UI
   + structured JSONL request logging (latency, route, refusal, evidence count)
```

## Tech Stack

| Layer | Choice |
| :--- | :--- |
| Language | Python 3.12 |
| Data Warehouse | Google BigQuery (5 Olist tables, parameterized queries) |
| Retrieval & Reranking | `BAAI/bge-small-en-v1.5` (384-d) + `cross-encoder/ms-marco-MiniLM-L-6-v2` |
| LLM | Gemini API (`google-genai`, structured JSON routing) |
| API & UI | FastAPI, Uvicorn, Pydantic, Streamlit |
| Packaging & CI | Docker, `docker-compose`, GitHub Actions (`pytest`) |

## Data & Corpus

- **Structured sales data:** Public [Olist Brazilian E-Commerce dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) loaded into BigQuery (`orders`, `order_items`, `products`, `customers`, `category_translation`).
- **Document corpus (`data/docs/`):** 36 synthetic operational Markdown documents (163 overlapping chunks) modeled around the Olist Brazilian marketplace—category guides, FAQs, freight/logistics manuals, seller governance policies, and **intentionally paired 2016 vs. 2018 policies** (`supersedes` / `superseded_by` frontmatter) to stress-test version-conflict handling. Four topics (loyalty points, physical stores, plastic gift cards, cross-border customs duties) are deliberately excluded to evaluate refusal accuracy.

## Evaluation Results

Evaluated offline against a frozen **50-question benchmark** (`eval/questions.jsonl`: 39 answerable across `easy`, `hard`, `conflict`, and `multi_doc` + 11 `unanswerable` near-misses). Retrieval is measured independently of LLM generation to isolate root causes and enable fast, reproducible experiments (`eval/run_eval.py`, artifacts in `eval/results/`).

| Run | Configuration | Recall@5 | MRR | Correct Refusal | False Refusal |
| :--- | :--- | :---: | :---: | :---: | :---: |
| `baseline` | `all-MiniLM-L6-v2`, `min_score=0.45` | 0.949 | 0.915 | 0.636 (7/11) | 0.051 (2/39) |
| `exp1_active_only` | + metadata filter (`superseded_by IS NULL`) | 0.949 | 0.953 | 0.636 (7/11) | 0.051 (2/39) |
| `exp2_bge_small` | + `BAAI/bge-small-en-v1.5` (old `min_score=0.45`) | 0.974 | 0.983 | 0.000 (0/11)* | 0.000 (0/39)* |
| `exp2_bge_small_calibrated` | + recalibrated `min_score=0.70` | **0.974** | **0.983** | 0.818 (9/11) | **0.000 (0/39)** |
| `exp3_bge_rerank` | + `ms-marco-MiniLM-L-6-v2` reranker, `min_score=0.0` | **0.974** | 0.970 | **1.000 (11/11)** | 0.051 (2/39) |

*\*Unrecalibrated MiniLM threshold; included to illustrate cosine-similarity scale shift across embedding models.*

### Key Findings & Failure Analysis

1. **Vector similarity ignores document versioning:** Under `baseline`, superseded 2016 policies outranked active 2018 policies on `q04`, `q23`, and `q42`. Filtering on `superseded_by` lifted `MRR` from **0.915 → 0.953** while keeping historical docs available via toggle (`active_only=False`).
2. **Embedding score distributions are non-transferable:** Upgrading to `BAAI/bge-small-en-v1.5` raised `Recall@5` (**0.949 → 0.974**) and `MRR` (**0.953 → 0.983**)—ranking 38/39 answerable questions #1—and cleanly separated real vs. out-of-scope queries once `min_score` was recalibrated to `0.70` (**0.818** correct refusal, **0.000** false refusal).
3. **Cross-encoder reranking eliminates near-miss hallucinations:** Bi-encoder retrieval still let unanswerable queries sharing shipping/tax vocabulary slip past `0.70` (`q30`: US import duty = `0.705`, `q50`: European customs fees = `0.729`). Reranking candidate pairs jointly dropped them to **`-6.016`** and **`-1.606`**, achieving **1.000 (11/11)** correct refusals at the trade-off of 2 false refusals on paraphrased queries (`q08`, `q14`) and slightly higher CPU latency.
4. **MRR dip on `exp3_bge_rerank` (`0.983 → 0.970`):** Driven by a single query (`q23`) where the reranker promoted `faq-order-cancellations-returns` above `policy-returns-2018`. Both contain the correct policy figures; the frozen eval set was kept unchanged to avoid tuning to the test.
5. **Ingestion edge case (BigQuery CSV autodetect):** `product_category_name_translation.csv` contains a UTF-8 BOM and two all-string columns, causing BigQuery `autodetect=True` to assign generic names (`string_field_0`, `string_field_1`). Handled reproducibly in `src/sql/load_bigquery.py` via BOM stripping and an explicit `SchemaField` definition alongside idempotent `WRITE_TRUNCATE` loads.

## Example Routing Behavior

| Question | Route | Evidence Returned |
| :--- | :---: | :--- |
| *"What is the return policy for sale items?"* | `docs` | Active March 2018 policy (`[policy-returns-2018::0]`, `[faq-order-cancellations-returns::1]`); 2016 policy filtered out |
| *"What are the top 5 product categories by revenue?"* | `sql` | Parameterized BigQuery SQL + exact rows (`health_beauty`: R\$ 1,233,131.72, `watches_gifts`: R\$ 1,166,176.98, ...) |
| *"Which states have the highest late delivery rates, and what logistics rules explain delays there?"* | `mixed` | BigQuery late-delivery rates (`AL`: 23.93%, `MA`: 19.67%, ..., `RJ`: 13.47%) paired with cited Northeast/North transit rules and RJ security restrictions |
| *"How do loyalty points work?"* | `docs` | Refused at retrieval gate (`Refused: True`); LLM synthesis skipped |

## Project Structure

```text
retail-rag/
├── data/docs/               # 36 versioned Markdown documents (versioned policies, FAQs, manuals)
├── docs/decision-logs.md    # Architecture & stack decisions
├── eval/
│   ├── questions.jsonl      # Frozen 50-question evaluation benchmark
│   ├── run_eval.py          # Offline retrieval & refusal evaluation harness
│   └── results/             # Reproducible JSON outputs per experiment
├── src/
│   ├── ingest/              # Frontmatter parser, overlapping chunker, embedding builder
│   ├── retrieval/           # VectorRetriever (local cosine + metadata filter) & CrossEncoderReranker
│   ├── answer/              # RAGPipeline with grounding prompt & citation formatting
│   ├── sql/                 # Idempotent BigQuery loader & parameterized SQL query library
│   ├── router/              # Gemini JSON router & mixed-path answer synthesizer
│   └── api/                 # FastAPI service (/health, /ask + JSONL logging) & Streamlit UI
├── tests/                   # Fast offline unit tests (dependency injection / FakeRetriever)
├── Dockerfile
├── docker-compose.yml
└── .github/workflows/ci.yml # Automated pytest on push/PR to main
```

## Quickstart

```bash
# 1. Environment & auth
python -m venv .venv
# Activate .venv, then:
pip install -r requirements.txt
cp .env.example .env         # set GEMINI_API_KEY and GCP_PROJECT_ID
gcloud auth application-default login

# 2. Build chunks & BGE embeddings
python -m src.ingest.chunking
python -c "from pathlib import Path; from src.ingest.embed import main; main('BAAI/bge-small-en-v1.5', Path('data/processed/embeddings_bge.npy'))"

# 3. Load Olist CSVs from data/raw/ into BigQuery
python -m src.sql.load_bigquery

# 4. Run locally
uvicorn src.api.app:app --reload    # API + Swagger docs at http://localhost:8000/docs
streamlit run src/api/ui.py         # UI at http://localhost:8501

#    Or with Docker Compose
docker compose up --build

# 5. Run tests & retrieval eval
pytest -v
python -m eval.run_eval
```

## Design Trade-offs & Future Work

- **Vector store abstraction:** `VectorRetriever` currently runs against local NumPy arrays (~250 KB for 163 chunks, sub-millisecond search) behind a single `.search()` interface, avoiding database overhead during evaluation while remaining straightforward to back with `pgvector` at larger scale.
- **Allowlisted SQL vs. Text-to-SQL:** Quantitative queries use 4 parameterized BigQuery templates to guarantee deterministic joins and eliminate SQL injection. Open-ended Text-to-SQL would be added as a fallback behind strict guardrails (read-only `SELECT`-only AST check, allowlisted tables, forced `LIMIT`, and BigQuery dry-run validation).
- **Threshold calibration:** Refusal cutoffs (`0.70` bi-encoder, `0.0` cross-encoder) were inspected on the 50-question benchmark; production deployment should split calibration vs. held-out test sets.
- **Generation evaluation:** Retrieval and refusal behavior are automated offline; end-to-end answer faithfulness was spot-checked manually and can be extended with a sampled LLM-judge evaluation script.
- **CI speed:** Current GitHub Actions installs full `requirements.txt` (including PyTorch) to verify clean Linux installs; splitting a minimal `requirements-ci.txt` for unit tests would cut CI runtime from ~4 min to ~15 s.