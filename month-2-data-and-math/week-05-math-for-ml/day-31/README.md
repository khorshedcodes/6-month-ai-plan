# Day 31: Vectors, Dot Product & Cosine Similarity

## Topics
- **Vectors** as lists of numbers representing features or text embeddings
- **Dot Product:** $\vec{a} \cdot \vec{b} = \sum_i a_i b_i$
- **Magnitude (L2 Norm):** $\|\vec{a}\| = \sqrt{\sum_i a_i^2}$
- **Cosine Similarity:**
  $$\cos(\theta) = \frac{\vec{a} \cdot \vec{b}}{\|\vec{a}\| \cdot \|\vec{b}\|}$$
- Why LLMs, vector databases (`pgvector`), and RAG use **Cosine Similarity** (angle vs length!)

## Files
- `vectors_similarity.py` — Pure Python & NumPy implementation of dot product, magnitude, cosine similarity, and a mini semantic search engine.
