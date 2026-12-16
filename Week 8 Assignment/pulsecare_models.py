

from pathlib import Path

import pandas as pd
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.metrics import (accuracy_score, confusion_matrix,
                             mean_squared_error, r2_score)
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

DATA_FILE = Path(__file__).parent / "Synthetic_patient-HealthCare-Monitoring_dataset.csv"


def load_data(path):
    
    df = pd.read_csv(path)
   
    df["Target_Alert"] = df["Heart Rate Alert"].map({"ABNORMAL": 1, "NORMAL": 0})
    return df


def scale_features(X_train, X_test):
   
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    return X_train_scaled, X_test_scaled


def run_classification(df):
   
    X = df[["SpO2 Level (%)", "Body Temperature (°C)",
            "Systolic Blood Pressure (mmHg)", "Diastolic Blood Pressure (mmHg)"]]
    y = df["Target_Alert"]

    # 80% training data, 20% testing data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42)
    X_train_scaled, X_test_scaled = scale_features(X_train, X_test)

    model = LogisticRegression()
    model.fit(X_train_scaled, y_train)
    y_pred_class = model.predict(X_test_scaled)

    print("--- Classification: Heart Rate Alert ---")
    print(f"Accuracy: {accuracy_score(y_test, y_pred_class):.4f}")
    print("Confusion Matrix:")
    print(confusion_matrix(y_test, y_pred_class))


def run_regression(df):
   
    X_reg = df[["Heart Rate (bpm)", "Diastolic Blood Pressure (mmHg)",
                "Body Temperature (°C)"]]
    y_reg = df["Systolic Blood Pressure (mmHg)"]

    X_train_reg, X_test_reg, y_train_reg, y_test_reg = train_test_split(
        X_reg, y_reg, test_size=0.2, random_state=42)

    model = LinearRegression()
    model.fit(X_train_reg, y_train_reg)
    y_pred_reg = model.predict(X_test_reg)

    print("\n--- Regression: Systolic Blood Pressure ---")
    print(f"R2 Score: {r2_score(y_test_reg, y_pred_reg):.4f}")
    print(f"Mean Squared Error: {mean_squared_error(y_test_reg, y_pred_reg):.4f}")


def main():
    df = load_data(DATA_FILE)
    run_classification(df)
    run_regression(df)


if __name__ == "__main__":
    main()
