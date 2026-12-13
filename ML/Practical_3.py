"""Practical 3: Bank Customer Churn Prediction (Neural Network)."""

# 1. Import libraries
from pathlib import Path
import pandas as pd
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    precision_score,
    recall_score,
)
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.preprocessing import StandardScaler


def main():
    # 2. Load dataset
    csv_path = Path(__file__).with_name("Churn_Modelling.csv")
    df = pd.read_csv(csv_path)

    # 3. Preprocess data
    df = df.drop(columns=["RowNumber", "CustomerId", "Surname"])
    df = pd.get_dummies(df, columns=["Geography", "Gender"], drop_first=True)
    X = df.drop(columns=["Exited"])
    y = df["Exited"]

    # 4. Split and scale data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    scaler = StandardScaler()
    X_train = scaler.fit_transform(X_train)
    X_test = scaler.transform(X_test)

    # 5. Define models (alpha regularization and early stopping reduce overfitting)
    models = {
        "Neural Network": MLPClassifier(
            hidden_layer_sizes=(32, 16),
            activation="relu",
            alpha=0.001,
            early_stopping=True,
            max_iter=300,
            random_state=42,
        ),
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
