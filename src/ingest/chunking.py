import json 
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
DOCS_DIR= ROOT/"data"/"docs"
OUT_FILE = ROOT / "data" / "processed" / "chunks.jsonl"

def parse_doc(path):
    text= Path(path).read_text(encoding="utf-8")
    _, header, body = text.split("---", 2)
    meta={}
    for line in header.strip().splitlines():
        key, value= line.split(":", 1)
        meta[key.strip()]= value.strip();
    return meta, body.strip()

def chunk_words(text, size=120, overlap= 30):
    words= text.split()
    step= size-overlap
    chunks=[]
    for start in range(0, len(words), step):
        chunks.append(" ".join(words[start:start+size]))
        if(size+start>= len(words)):
            break
    return chunks

def build_chunks(size=120, overlap=30):
    records=[]
    for path in sorted(DOCS_DIR.glob("*.md")):
        meta, body=parse_doc(path)
        for i, text in enumerate(chunk_words(body, size, overlap)):
            records.append({
                "chunk_id": f"{meta['doc_id']}::{i}",
                "doc_id": meta["doc_id"],
                "title": meta["title"],
                "doc_type": meta["doc_type"],
                "effective_date":meta["effective_date"],
                "superseded_by": meta.get("superseded_by"),
                "supersedes": meta.get("supersedes"),
                "text": text,
            })
    return records
if __name__ == "__main__":
    records = build_chunks()
    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    with OUT_FILE.open("w", encoding="utf-8") as f:
        for r in records:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    docs = {r["doc_id"] for r in records}
    avg = sum(len(r["text"].split()) for r in records) / len(records)
    print(f"{len(docs)} docs -> {len(records)} chunks, avg {avg:.0f} words")
