
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# 1. Load the dataset

DATA_FILE = Path(__file__).parent / "Synthetic_patient-HealthCare-Monitoring_dataset (1).csv"

data = pd.read_csv(DATA_FILE)

# Clean column names and categorical values
data.columns = data.columns.str.strip()

for col in ["Predicted Disease", "Blood Pressure Alert", "Heart Rate Alert"]:
    data[col] = data[col].astype("string").str.strip()

for col in ["Blood Pressure Alert", "Heart Rate Alert"]:
    data[col] = data[col].str.upper()

data = data.drop_duplicates()

print("Dataset shape:", data.shape)
print("\nMissing values:")
print(data.isna().sum())

sns.set_theme(style="whitegrid")


# 2. Box plot: Systolic BP by Predicted Disease
# Identify outliers using the 1.5 x IQR rule.

def find_outliers(df):
    group = df.groupby("Predicted Disease")[
        "Systolic Blood Pressure (mmHg)"
    ]

    q1 = group.transform(lambda x: x.quantile(0.25))
    q3 = group.transform(lambda x: x.quantile(0.75))
    iqr = q3 - q1

    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr

    return df[
        (df["Systolic Blood Pressure (mmHg)"] < lower) |
        (df["Systolic Blood Pressure (mmHg)"] > upper)
    ]


outliers = find_outliers(
    data.dropna(
        subset=["Predicted Disease", "Systolic Blood Pressure (mmHg)"]
    )
)

plt.figure(figsize=(11, 6))

sns.boxplot(
    data=data,
    x="Predicted Disease",
    y="Systolic Blood Pressure (mmHg)",
    color="skyblue",
    showfliers=False
)

sns.stripplot(
    data=outliers,
    x="Predicted Disease",
    y="Systolic Blood Pressure (mmHg)",
    color="red",
    size=4,
    jitter=True,
    alpha=0.6
)

plt.title("Systolic Blood Pressure by Predicted Disease")
plt.xlabel("Predicted Disease")
plt.ylabel("Systolic Blood Pressure (mmHg)")
plt.xticks(rotation=15)
plt.tight_layout()
plt.savefig("boxplot_systolic.png", dpi=150)
plt.show()


# 3. Scatter plot: Systolic vs Diastolic BP
# Use hue to distinguish NORMAL and ABNORMAL alerts.

plt.figure(figsize=(10, 7))

sns.scatterplot(
    data=data,
    x="Systolic Blood Pressure (mmHg)",
    y="Diastolic Blood Pressure (mmHg)",
    hue="Blood Pressure Alert",
    palette={
        "NORMAL": "#0072B2",
        "ABNORMAL": "#D55E00"
    },
    alpha=0.5,
    s=15
)

plt.title("Systolic vs Diastolic Blood Pressure by Alert")
plt.xlabel("Systolic Blood Pressure (mmHg)")
plt.ylabel("Diastolic Blood Pressure (mmHg)")
plt.legend(title="Blood Pressure Alert")
plt.tight_layout()
plt.savefig("scatter_bp_alert.png", dpi=150)
plt.show()


# 4. Grouped bar plot: Average Heart Rate
# Compare disease categories using Heart Rate Alert as hue.

plt.figure(figsize=(11, 6))

sns.barplot(
    data=data,
    x="Predicted Disease",
    y="Heart Rate (bpm)",
    hue="Heart Rate Alert",
    estimator="mean",
    errorbar=None,
    palette={
        "NORMAL": "#0072B2",
        "ABNORMAL": "#D55E00"
    }
)

plt.title("Average Heart Rate by Predicted Disease and Heart Rate Alert")
plt.xlabel("Predicted Disease")
plt.ylabel("Average Heart Rate (bpm)")
plt.xticks(rotation=15)
plt.legend(title="Heart Rate Alert")
plt.tight_layout()
plt.savefig("barplot_heart_rate.png", dpi=150)
plt.show()


print("\nAnalysis completed successfully.")
print("Three visualization charts have been saved.")
