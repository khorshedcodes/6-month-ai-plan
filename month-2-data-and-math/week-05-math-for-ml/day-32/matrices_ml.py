# Day 32: Matrices, Matrix Multiplication (@) & ML Linear Layer (X @ W + b)
# Write your implementation here once Stage 1 Q&A is complete.
import numpy as np
X_list = [
    [35.0, 210.0, 2.0],
    [42.0, 195.0, 5.0],
    [28.0, 215.0, 1.0],
    [48.0, 185.0, 7.0],
]
w_list = [0.5, -0.2, 3.0]
bias = 25.0


def mat_vec_mul(matrix:list[float],vec:list[float]) -> list[float]:
    result = []
    if len(matrix[0]) != len(vec):
        raise ValueError
    for row in matrix:
        dot = sum([(n*vec[ind]) for ind,n in enumerate(row,start=0)])
        result.append(dot)
    return (result)

# print([score + bias for score in mat_vec_mul(X_list, w_list)])

X = np.array(X_list)
w = np.array(w_list)
predictions = X@w+bias
# print(predictions)
# print(predictions.shape)
W = np.array([
    [0.5,  10.0],   # temp_c weights
    [-0.2, -1.0],   # pressure_bar weights
    [3.0,  50.0],   # age_years weights
])
b = np.array([25.0, 200.0])

outputs = X@W+b
print(X.shape)
print(W.shape)
print(outputs.shape)
print(outputs)
