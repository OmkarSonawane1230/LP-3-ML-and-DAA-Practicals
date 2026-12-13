"""Practical 5: Diabetes Classification (KNN)."""

# 1. Import libraries
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    precision_score,
    recall_score,
)
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler


def main():
    # 2. Load dataset
    csv_path = Path(__file__).with_name("diabetes.csv")
    df = pd.read_csv(csv_path)

    # 3. Preprocess data
    zero_cols = ["Glucose", "BloodPressure", "SkinThickness", "Insulin", "BMI"]
    df[zero_cols] = df[zero_cols].replace(0, np.nan)
    df = df.fillna(df.median(numeric_only=True))
    X = df.drop(columns=["Outcome"])
    y = df["Outcome"]

    # 4. Split and scale data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    scaler = StandardScaler()
    X_train = scaler.fit_transform(X_train)
    X_test = scaler.transform(X_test)

    # 5. Define models
    models = {
        "KNN": KNeighborsClassifier(n_neighbors=5),
    }

    # 6. Train and evaluate models
    for name, model in models.items():
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)
        acc = accuracy_score(y_test, y_pred)
        print(f"\n--- {name} ---")
        print(f"Accuracy   : {acc:.3f}")
        print(f"Error Rate : {1 - acc:.3f}")
        print(f"Precision  : {precision_score(y_test, y_pred, zero_division=0):.3f}")
        print(f"Recall     : {recall_score(y_test, y_pred, zero_division=0):.3f}")
        print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))
        print(
            "Classification Report:\n",
            classification_report(y_test, y_pred, zero_division=0),
        )


if __name__ == "__main__":
    main()
