import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_squared_error

# Load the data and remove incomplete or invalid rides.
csv_path = "uber.csv"
df = pd.read_csv(csv_path)
df = df.dropna(subset=["fare_amount", "pickup_datetime", "pickup_longitude", "pickup_latitude", "dropoff_longitude", "dropoff_latitude"])
df = df[df["fare_amount"] > 0].copy()
df["pickup_datetime"] = pd.to_datetime(df["pickup_datetime"], errors="coerce", utc=True)
df = df.dropna(subset=["pickup_datetime"])
df.head()

# Calculate straight-line distance in kilometers using the Haversine formula.
lat1, lon1 = np.radians(df["pickup_latitude"]), np.radians(df["pickup_longitude"])
lat2, lon2 = np.radians(df["dropoff_latitude"]), np.radians(df["dropoff_longitude"])
a = np.sin((lat2 - lat1) / 2) ** 2 + np.cos(lat1) * np.cos(lat2) * np.sin((lon2 - lon1) / 2) ** 2
df["distance_km"] = 6371 * 2 * np.arcsin(np.sqrt(a))
df["hour"] = df["pickup_datetime"].dt.hour
df["day"] = df["pickup_datetime"].dt.dayofweek
df["passenger_count"] = df.get("passenger_count", 1).fillna(1) if "passenger_count" in df else 1
df = df[df["distance_km"].between(0.1, 100)]
df[["fare_amount", "distance_km", "hour", "day"]].describe()

# Inspect fare outliers and feature correlations.
sns.boxplot(x=df["fare_amount"])
plt.show()
features = ["distance_km", "hour", "day", "passenger_count"]
sns.heatmap(df[features + ["fare_amount"]].corr(), annot=True, cmap="coolwarm")
plt.show()
# Keep fares within the IQR outlier bounds for modeling.
q1, q3 = df["fare_amount"].quantile([0.25, 0.75])
df = df[df["fare_amount"].between(q1 - 1.5 * (q3 - q1), q3 + 1.5 * (q3 - q1))]
# Limit the sample to make the random forest practical on a laptop.
df = df.sample(min(len(df), 50000), random_state=42)

# Train and compare both regression models.
X, y = df[features], df["fare_amount"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
models = {
    "Linear Regression": LinearRegression(),
    "Random Forest": RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1)
}
for name, model in models.items():
    model.fit(X_train, y_train)
    pred = model.predict(X_test)
    rmse = np.sqrt(mean_squared_error(y_test, pred))
    print(f"{name}: R2={r2_score(y_test, pred):.3f}, RMSE={rmse:.3f}")