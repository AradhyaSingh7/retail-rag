# Decision log

## 2026-10-11: Dataset
- Decision: Olist Brazilian E-commerce
- Why: has product categories, customer state (region) and order dates, which my example questions need
- Alternatives: H&M (no region field, very large), UCI Online Retail II (no categories)

## 2026-10-11: Vector store
- Decision: pgvector (PostgreSQL), kept behind a small interface
- Why: adds PostgreSQL practice, fits Docker setup later
- Alternatives: simple local store (fallback if Docker causes trouble)

## 2026-10-11: Embedding model
- Decision: all-MiniLM-L6-v2 first, compare with a stronger model in M2

## 2026-10-12: Python version
- Decision: Python 3.12 (3.10 triggered library deprecation warnings; 3.14 risks missing ML packages)

## 2026-10-12: Cloud billing
- Decision: BigQuery sandbox only, no billing account linked, so no charges are possible