# PulseCare Health Systems: analysis of wearable sensor readings.
from pathlib import Path

import numpy as np
import pandas as pd

FILE_NAME = "Synthetic_patient-HealthCare-Monitoring_dataset.csv"
FEVER_LIMIT = 37.5   # degrees Celsius
LOW_SPO2_LIMIT = 90  # percent


def load_data(path):
    """Read the CSV file into a pandas DataFrame."""
    return pd.read_csv(path)


def inspect_data(df):
    """Task 1: show the first rows, the size and the missing values."""
    print("First 5 records:")
    print(df.head().to_string(index=False))
    rows, columns = df.shape
    print(f"\nTotal rows: {rows}\nTotal columns: {columns}")


def count_missing(df):
    """Task 1: count NaN values and blank text in every column."""
    # Text that is empty or only spaces is also treated as missing
    cleaned = df.replace(r"^\s*$", np.nan, regex=True)
    return cleaned.isna().sum()


def filter_high_risk(df):
    """Task 2: count falls, low oxygen and abnormal heart rate alerts."""
    falls = df[df["Fall Detection"] == "Yes"]
    low_spo2 = df[df["SpO2 Level (%)"] < LOW_SPO2_LIMIT]
    abnormal_hr = df[df["Heart Rate Alert"] == "ABNORMAL"]
    print(f"Fall cases: {len(falls)}")
    print(f"Records with SpO2 below {LOW_SPO2_LIMIT}%: {len(low_spo2)}")
    print(f"ABNORMAL heart rate alerts: {len(abnormal_hr)}")


def disease_averages(df):
    """Task 3: average heart rate and temperature for each disease."""
    columns = ["Heart Rate (bpm)", "Body Temperature (°C)"]
    return df.groupby("Predicted Disease")[columns].mean().round(2)


def add_fever_status(df):
    """Task 3: return a copy of the data with a Fever_Status column."""
    result = df.copy()
    result["Fever_Status"] = np.where(
        result["Body Temperature (°C)"] > FEVER_LIMIT, "Fever", "Normal"
    )
    return result


def main():
    """Run the whole pipeline in order."""
    df = load_data(Path(__file__).parent / FILE_NAME)

    print("=== TASK 1: Inspect the data ===")
    inspect_data(df)
    missing = count_missing(df)
    print("\nMissing values per column:")
    print(missing.to_string())
    print(f"Total missing values: {missing.sum()}")

    print("\n=== TASK 2: High-risk patient groups ===")
    filter_high_risk(df)

    print("\n=== TASK 3: Summaries and new column ===")
    print(disease_averages(df).to_string())
    df = add_fever_status(df)
    print("\nFever_Status counts:")
    print(df["Fever_Status"].value_counts().to_string())
    print(f"\nPatients with a fever: {(df['Fever_Status'] == 'Fever').sum()}")
    print("\nPatients per Predicted Disease:")
    print(df["Predicted Disease"].value_counts().to_string())


if __name__ == "__main__":
    main()
