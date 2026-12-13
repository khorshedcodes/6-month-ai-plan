# Day 40: End-to-End Production Churn Pipeline (SimpleImputer + joblib)
# Write your implementation here once Stage 1 Q&A is complete.
from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler,OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.metrics import accuracy_score,confusion_matrix
import joblib 
import numpy as np

BASE_DIR = Path(__file__).resolve().parent

df = pd.read_csv(BASE_DIR/'customer_churn.csv')
# print(df.isna().sum())
num_cols = ["monthly_bill","tenure_months","support_tickets"]
cat_cols = ["contract_type"]

X = df[num_cols+cat_cols]
y = df["churn"]

X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2,random_state=42,stratify=y)

num_pipe = Pipeline([
    ('imputer',SimpleImputer(strategy="median")),
("scaler",StandardScaler())
])

cat_pipe =Pipeline([
    ("imputer",SimpleImputer(strategy="most_frequent")),
    ("encoder",OneHotEncoder(handle_unknown="ignore"))
])



preprocessor = ColumnTransformer(
    transformers=[
        ("num",num_pipe,num_cols),
        ('cat',cat_pipe,cat_cols)
    ]
)

pipe = Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        ("model",LogisticRegression())
    ]
)

pipe.fit(X_train,y_train)
y_pred = pipe.predict(X_test)

print(accuracy_score(y_test,y_pred))
print(confusion_matrix(y_test,y_pred))

joblib.dump(pipe,BASE_DIR/"churn_model.joblib")

loaded_model = joblib.load(BASE_DIR/"churn_model.joblib")

messy_customers = pd.DataFrame([
    [np.nan,2,6,"Month-to_Month"],
    [45.0,30,0,np.nan]
],columns=num_cols+cat_cols)


print(loaded_model.predict(messy_customers))
print(loaded_model.predict_proba(messy_customers)[:,1])