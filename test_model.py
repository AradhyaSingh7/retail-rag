from sentence_transformers import SentenceTransformer
import numpy as np

model = SentenceTransformer("all-MiniLM-L6-v2")

sentences = [
    "How do I return a damaged product?",
    "Refunds are issued within 7 days of receiving the returned item.",
    "Do you offer loyalty points for repeat customers?",
]

emb = model.encode(sentences, normalize_embeddings=True)

print("Shape:", emb.shape)
print("First 5 numbers of vector 0:", emb[0][:5])
print("Similarity matrix:")
print(np.round(emb @ emb.T, 2))