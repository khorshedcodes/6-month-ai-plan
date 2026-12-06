# Day 35: Week 5 Closed-Book Math & NumPy Exam
# Write your independent solution here once Part 2 begins.

import numpy as np

query = np.array([1.0, 2.0, 0.0])
doc_1 = np.array([2.0, 4.0, 0.0])
doc_2 = np.array([0.0, 0.0, 5.0])

def cosine_similarity(a:np.ndarray,b:np.ndarray) -> float:
    dot_product = np.dot(a,b)
    mag_a = np.linalg.norm(a)
    mag_b= np.linalg.norm(b)

    return dot_product/(mag_a*mag_b)

print(cosine_similarity(query,doc_1))
print(cosine_similarity(query,doc_2))

X = np.array([
    [10.0, 2.0],
    [20.0, 4.0],
    [30.0, 6.0],
])
W = np.array([
    [0.5, 1.0],
    [2.0, 3.0],
])
b = np.array([1.0, 5.0])

out = X@W + b
print(out.shape,out)

def f(x):
    return (x-5)**2

def df(x):
    return 2*(x-5)

x = 12.0
lr = 0.1
steps = 30

for _ in range(30):
    grad = df(x)
    x = x - lr*grad

final_loss = df(x)

print(f"Final x: {x:.6f}")
print(f"Final loss: {final_loss:.12f}")