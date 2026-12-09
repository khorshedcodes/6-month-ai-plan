# Day 38: Binary Classification with Logistic Regression
# Predicting CNG Compressor Faults (0 = Normal, 1 = Fault)
# Write your implementation here once Stage 1 Q&A is complete.
from pathlib import Path
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score,confusion_matrix
from sklearn.model_selection import train_test_split

ROOT_DIR = Path(__file__).resolve().parent


df = pd.read_csv(ROOT_DIR/"compressor_faults.csv")
X = df[["temp_c","vibration_mm_s","pressure_drop_bar"]]
y = df["fault"]

X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2,random_state=42,stratify=y)
print(y_train.value_counts())
print(y_test.value_counts())

model = LogisticRegression()
model.fit(X_train,y_train)

y_pred = model.predict(X_test)
fault_probs =model.predict_proba(X_test)[:,1]
print(accuracy_score(y_test,y_pred))
print(confusion_matrix(y_test,y_pred))
print(y_test.values)
print(y_pred)
print(fault_probs)

live_sensors = pd.DataFrame(
    [
        [33.0, 1.3, 0.6],
        [40.5, 2.7, 2.0],
        [49.5, 4.9, 4.4],
    ],
    columns=["temp_c", "vibration_mm_s", "pressure_drop_bar"],
)

live_probs = model.predict_proba(live_sensors)[:,1]
default_preds = model.predict(live_sensors)
early_warnings =(live_probs >= 0.30).astype(int)

print(live_probs,default_preds,early_warnings)