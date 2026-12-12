# Day 39: Feature Scaling, OneHotEncoder & Production Scikit-Learn Pipeline
# Write your implementation here once Stage 1 Q&A is complete.
from pathlib import Path 
from sklearn.model_selection import train_test_split
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler,OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score,confusion_matrix

BASE_DIR = Path(__file__).resolve().parent

df = pd.read_csv(BASE_DIR/"loan_approval.csv")

num_cols = ['annual_income_usd',"credit_history_years","debt_to_income"]
cat_cols = ["employment_type"]

X = df[num_cols+cat_cols]
y = df['approved']

X_train,X_test,y_train,y_test = train_test_split(X,y, test_size=0.2, random_state=42,stratify=y)

preprocessor = ColumnTransformer(
    transformers = [
('num',StandardScaler(),num_cols),
("cat",OneHotEncoder(handle_unknown="ignore"),cat_cols)
    ]
)


pipe = Pipeline(
    steps = [
        ("preprocess", preprocessor),
        ("model",LogisticRegression())
    ]
)

pipe.fit(X_train,y_train)
y_pred = pipe.predict(X_test)
probs = pipe.predict_proba(X_test)[:,1]

print(accuracy_score(y_test,y_pred))
print(confusion_matrix(y_test,y_pred))

new_applicants= pd.DataFrame([[90000,9,0.20,"Full-Time"],[35000,1,0.55,"Freelance"]],  columns=num_cols + cat_cols,)

y_pred = pipe.predict(new_applicants)
probs = pipe.predict_proba(new_applicants)[:,1]

print (y_pred)
print(probs)