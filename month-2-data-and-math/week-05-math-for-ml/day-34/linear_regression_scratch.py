# Day 34: Linear Regression from Scratch using NumPy & Gradient Descent
# Fit y = w*x + b without Scikit-Learn, and plot the loss curve!
# Write your implementation here once Stage 1 Q&A is complete.
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

np.random.seed(42)
x = np.linspace(0,10,50)
y = 2.5*x+7.0+np.random.normal(0,1.0,size=len(x))
w = 0.0
b = 0.0
lr= 0.01 
epochs = 1000
loss_history = []

for epoch in range(epochs):
    y_pred = w*x+b
    error = y_pred -y 
    loss = np.mean(error**2)
    loss_history.append(loss)
    n= len(x)
    dw=(2/n)*np.sum(error*x)
    db = (2/n)* np.sum(error)
    w = w-lr*dw
    b=b-lr*db
    if epoch%100 == 0:
        print(epoch,loss,w,b)
x_new =w * 12.0 + b
print(f"Final w - {w:.1f}, b - {b:.1f}, New unseen - {x_new:.1f}")

DATA_DIR = Path(__file__).resolve().parent
fig,ax = plt.subplots()
ax.plot(loss_history)
fig.savefig(DATA_DIR/"loss_curve.png")
plt.close(fig)

fig,ax = plt.subplots()
ax.scatter(x,w*x+b,color="red")
fig.savefig(DATA_DIR/"regression_fit.png")
plt.close(fig)