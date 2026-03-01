import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def run_eda():
    df = pd.read_csv("data/raw/Telco-Customer-Churn.csv")

    plt.figure(figsize=(14, 4))

    plt.subplot(1, 4, 1)
    sns.countplot(x="gender", data=df)
    plt.title("Gender Distribution")

    plt.subplot(1, 4, 2)
    sns.countplot(x="SeniorCitizen", data=df)
    plt.title("SeniorCitizen Distribution")

    plt.subplot(1, 4, 3)
    sns.countplot(x="Partner", data=df)
    plt.title("Partner Distribution")

    plt.subplot(1, 4, 4)
    sns.countplot(x="Dependents", data=df)
    plt.title("Dependents Distribution")

    plt.tight_layout()
    plt.show()

    plt.figure(figsize=(6, 4))
    sns.countplot(x="Churn", hue="Contract", data=df)
    plt.title("Churn vs Contract Type")
    plt.show()

    plt.figure(figsize=(6, 4))
    sns.boxplot(x="Churn", y="MonthlyCharges", data=df)
    plt.title("Monthly Charges vs Churn")
    plt.show()