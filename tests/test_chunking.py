from src.ingest.chunking import chunk_words

def test_chunks_overlap_and_cover_all_words():
    text=" ".join(f"w{i}" for i in range(300))
    chunks= chunk_words(text, size=120, overlap=30)
    assert len(chunks)==3
    assert chunks[0].split()[-30:] == chunks[1].split()[:30]
    assert chunks[-1].split()[-1]=="w299"