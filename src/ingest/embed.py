import json
import sys
from pathlib import Path

import numpy as np
from sentence_transformers import SentenceTransformer

# Project root = three levels up from this file (src/ingest/embed.py)
ROOT = Path(__file__).resolve().parents[2]
PROCESSED = ROOT / "data" / "processed"
CHUNKS_PATH = PROCESSED / "chunks.jsonl"
EMB_PATH = PROCESSED / "embeddings.npy"
MODEL_NAME = "all-MiniLM-L6-v2"


def load_chunks():
    if not CHUNKS_PATH.exists():
        print(f"Could not find {CHUNKS_PATH}")
        print("JSON files found under data\\ :")
        for p in (ROOT / "data").rglob("*.json*"):
            print("  ", p)
        print("Fix CHUNKS_PATH at the top of this file, then rerun.")
        sys.exit(1)
    with open(CHUNKS_PATH, "r", encoding="utf-8") as f:
        chunks = [json.loads(line) for line in f if line.strip()]
    if "text" not in chunks[0]:
        print("Your chunks have these keys:", list(chunks[0].keys()))
        print('Change the "text" key below to match.')
        sys.exit(1)
    return chunks


def main(model_name: str=MODEL_NAME, out_path: Path= EMB_PATH):
    chunks = load_chunks()
    texts = [c["text"] for c in chunks]
    print(f"Loaded {len(texts)} chunks. Encoding with {model_name}...")

    model = SentenceTransformer(model_name)
    embeddings = model.encode(
        texts,
        batch_size=32,
        normalize_embeddings=True,
        show_progress_bar=True,
    )
    print("Embeddings shape:", embeddings.shape)  # expect (163, 384)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    np.save(out_path, embeddings)
    print("Saved to", out_path)

    # Sanity check: nearest chunks for one in-scope and one out-of-scope question
    def top3(query):
        q = model.encode([query], normalize_embeddings=True)[0]
        scores = embeddings @ q
        best = np.argsort(scores)[::-1][:3]
        print(f"\nQuery: {query}")
        for i in best:
            print(f"  score={scores[i]:.3f} | chunk {i} | {texts[i][:90]}...")

    top3("How long do refunds take?")
    top3("How many loyalty points do I earn per purchase?")  # likely out of scope


if __name__ == "__main__":
    main()