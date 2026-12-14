# Day 41: Cross-Validation & Hyperparameter Tuning with GridSearchCV
# Real dataset: sklearn.datasets.load_breast_cancer (569 samples, 30 features)
# Write your implementation here once Stage 1 Q&A is complete.

from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split,cross_val_score,GridSearchCV
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score,confusion_matrix

data = load_breast_cancer()

X = data.data
y = data.target

# print(X.shape)
# print(y.shape)

X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2,random_state=42,stratify=y)

pipe = Pipeline(
    steps=[
        ("scaler",StandardScaler()),
        ("clf",LogisticRegression(max_iter=1000))
    ]
)


scores = cross_val_score(pipe,X_train,y_train,cv=5,scoring="accuracy")

# print("5-fold scores:", scores)
# print("Mean CV accuracy:", scores.mean())
# print("CV Std:", scores.std())

param_grid = {
    "clf__C": [0.001, 0.01, 0.1, 1.0, 10.0, 100.0]
}
grid = GridSearchCV(pipe, param_grid, cv=5, scoring="accuracy")
grid.fit(X_train,y_train)
print("Best params:", grid.best_params_)
print("Best CV score:", grid.best_score_)
best_model = grid.best_estimator_
y_pred = grid.predict(X_test)

print(accuracy_score(y_test,y_pred))
print(confusion_matrix(y_test,y_pred))