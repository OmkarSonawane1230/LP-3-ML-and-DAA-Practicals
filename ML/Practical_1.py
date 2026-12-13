"""Practical 1: Uber Ride Price Prediction (Linear Regression & Random Forest)."""

# 1. Import libraries
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler


def main():
    # 2. Load dataset
    csv_path = Path(__file__).with_name("uber.csv")
    df = pd.read_csv(csv_path)

    # 3. Preprocess data
    df = df.dropna()
    df = df[df["fare_amount"] > 0]
    df["pickup_datetime"] = pd.to_datetime(
        df["pickup_datetime"], errors="coerce", utc=True
    )
    df = df.dropna(subset=["pickup_datetime"])

    lat1, lon1 = np.radians(df["pickup_latitude"]), np.radians(df["pickup_longitude"])
    lat2, lon2 = np.radians(df["dropoff_latitude"]), np.radians(df["dropoff_longitude"])
    a = (
        np.sin((lat2 - lat1) / 2) ** 2
        + np.cos(lat1) * np.cos(lat2) * np.sin((lon2 - lon1) / 2) ** 2
    )
    df["distance_km"] = 6371 * 2 * np.arcsin(np.sqrt(np.clip(a, 0, 1)))
    df["hour"] = df["pickup_datetime"].dt.hour
    df["day"] = df["pickup_datetime"].dt.dayofweek
    df = df[df["distance_km"].between(0.1, 100)]

    features = ["distance_km", "hour", "day", "passenger_count"]
    sns.boxplot(x=df["fare_amount"])
    plt.title("Fare Outliers")
    plt.show()

    sns.heatmap(df[features + ["fare_amount"]].corr(), annot=True, cmap="coolwarm")
    plt.title("Feature Correlation")
    plt.show()

    q1, q3 = df["fare_amount"].quantile([0.25, 0.75])
    iqr = q3 - q1
    df = df[df["fare_amount"].between(q1 - 1.5 * iqr, q3 + 1.5 * iqr)]
    df = df.sample(min(len(df), 50_000), random_state=42)

    X = df[features]
    y = df["fare_amount"]

    # 4. Split and scale data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    scaler = StandardScaler()
    X_train = scaler.fit_transform(X_train)
    X_test = scaler.transform(X_test)

    # 5. Define models
    models = {
        "Linear Regression": LinearRegression(),
        "Random Forest": RandomForestRegressor(
            n_estimators=100, random_state=42, n_jobs=-1
        ),
    }

    # 6. Train and evaluate models
    for name, model in models.items():
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)
        r2 = r2_score(y_test, y_pred)
        rmse = np.sqrt(mean_squared_error(y_test, y_pred))
        print(f"\n--- {name} ---")
        print(f"R2 Score   : {r2:.3f}")
        print(f"RMSE       : {rmse:.3f}")


if __name__ == "__main__":
    main()
