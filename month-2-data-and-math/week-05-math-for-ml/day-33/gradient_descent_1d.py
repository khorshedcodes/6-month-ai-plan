# Day 33: 1D Gradient Descent from Scratch
# Minimizing f(x) = (x - 3)^2 and experimenting with learning rates.
# Write your implementation here once Stage 1 Q&A is complete.


def loss(x:float) -> float:
    return (x-3)**2

def gradient(x:float) -> float:
    return 2*(x-3)

def gradient_descent(start_x:float,lr:float,steps:int) -> float:
    x = start_x
    for step in range(steps):
        grad = gradient(x)
        x=x-(lr*grad)
        print(step)
        print(x)
        print(loss(x))
    return x


gradient_descent(start_x=10.0,lr=0.1,steps=30)