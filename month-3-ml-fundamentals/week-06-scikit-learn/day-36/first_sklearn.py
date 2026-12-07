# Day 36: Train/Test Split & First Scikit-Learn Model
# Write your implementation here once Stage 1 Q&A is complete.
from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression


ROOT_DIR = Path(__file__).resolve().parent

df = pd.read_csv(ROOT_DIR/"housing_data.csv")
X = df[["sqft","bedrooms","age_years"]]
y = df["price_k"]


X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2,random_state=42)


model = LinearRegression()
model.fit(X_train,y_train)
print(model.coef_)
print(model.intercept_)

y_pred = model.predict(X_test)
print(y_test.values,y_pred)

new_apt = pd.DataFrame([[1800,3,5]],columns=["sqft","bedrooms","age_years"])
print(f"Predicted price ($K): {model.predict(new_apt)}")