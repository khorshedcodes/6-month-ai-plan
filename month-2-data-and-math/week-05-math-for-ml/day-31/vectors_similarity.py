# Day 31: Vectors, Dot Product & Cosine Similarity (Foundation of Embeddings & RAG)
# Write your implementation here once Stage 1 Q&A is complete.
import math

def dot_product(a:list[float],b:list[float])-> float:
    if len(a) != len(b):
        raise ValueError
    zip_list = zip(a,b)
    total = 0
    for x,y in zip_list:
        total += x*y
    return total

def magnitude(v:list[float]) -> float:
    total = 0
    for n in v:
        total += n*n
    return math.sqrt(total)

def cosine_similarity(a:list[float],b:list[float]) -> float:
    dot_prod = dot_product(a,b)
    mag_a = magnitude(a)
    mag_b = magnitude(b)
    if mag_a == 0 or mag_b == 0:
        return 0.0
    return dot_prod/(mag_a*mag_b)

doc_a = [1.0, 1.0, 0.0]   # Short Python+AI doc
doc_b = [2.0, 2.0, 0.0]   # Longer Python+AI doc
doc_c = [0.0, 0.0, 1.0]   # Cooking doc

print(cosine_similarity(doc_a, doc_b))
print(cosine_similarity(doc_a, doc_c))

docs = {
    "Python AI Guide":       [3, 4, 0, 0],
    "Compressor Manual":     [0, 0, 5, 0],
    "AI for CNG Sensors":    [1, 3, 4, 0],
    "Italian Pasta Recipes": [0, 0, 0, 5],
}
query = [1, 2, 3, 0]  # User asks: "How to use Python & AI for compressor sensors?"
new_list = []
for item,vac in docs.items():
    cs = cosine_similarity(query,vac)
    new_list.append((cs,item))

higest_similarity = sorted(new_list,key=lambda x:x[1],reverse=True)

for x in higest_similarity:
    print(x)