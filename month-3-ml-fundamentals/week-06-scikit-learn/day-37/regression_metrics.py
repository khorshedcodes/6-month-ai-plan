# Day 37: Evaluating Regression Models (MAE, MSE, RMSE, R²)
# Write your implementation here once Stage 1 Q&A is complete.
import pandas as pd
from pathlib import Path
from sklearn.metrics import mean_absolute_error,mean_squared_error,root_mean_squared_error,r2_score
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

ROOT_DIR = Path(__file__).resolve().parent

df = pd.read_csv(ROOT_DIR/"energy_usage.csv")

def evaluate_model(name:str,y_true,y_pred) -> None:
    mae = mean_absolute_error(y_true,y_pred)
    mse = mean_squared_error(y_true,y_pred)
    rmse= root_mean_squared_error(y_true,y_pred)
    r2 = r2_score(y_true,y_pred)
    print(f"MEA - {mae:.2f}")
    print(f"MSE - {mse:.2f}")
    print(f"RMSE - {rmse:.2f}")
    print(f"R2 - {r2:.2f}")


X_base = df[["ambient_temp_c"]]
y = df["energy_kwh"]

X_train,X_test,y_train,y_test = train_test_split(X_base,y,test_size=0.2,random_state=42)

model = LinearRegression()
model.fit(X_train,y_train)

y_pred = model.predict(X_test)
evaluate_model("Baseline(1 Feature)",y_test,y_pred)

X_full = df[["operating_hours","ambient_temp_c","gas_compressed_m3"]]
y = df['energy_kwh']

X_train,X_test,y_train,y_test = train_test_split(X_full,y,test_size=0.2,random_state=42)

model = LinearRegression()
model.fit(X_train,y_train)
y_pred = model.predict(X_test)

evaluate_model("Full Model(3 features)",y_test,y_pred)