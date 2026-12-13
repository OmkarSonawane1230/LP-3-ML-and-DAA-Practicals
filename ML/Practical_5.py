import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import confusion_matrix, accuracy_score, precision_score, recall_score

# Load the data and separate features from the outcome.
df = pd.read_csv("diabetes.csv")
target = "Outcome" if "Outcome" in df.columns else df.columns[-1]
X = df.drop(columns=[target]).apply(pd.to_numeric, errors="coerce")
y = pd.to_numeric(df[target], errors="coerce")
X = X.loc[y.notna()].copy()
y = y.loc[y.notna()].astype(int)
# Replace impossible zero measurements with the column median.
for col in ["Glucose", "BloodPressure", "SkinThickness", "Insulin", "BMI"]:
    if col in X.columns:
        X[col] = X[col].replace(0, pd.NA)
X = X.fillna(X.median())
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Scaling is important because KNN uses distances between rows.
model = make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=5))
model.fit(X_train, y_train)
pred = model.predict(X_test)

# Print the requested classification measures.
accuracy = accuracy_score(y_test, pred)
print("Confusion matrix:\n", confusion_matrix(y_test, pred))
print("Accuracy:", round(accuracy, 3))
print("Error rate:", round(1 - accuracy, 3))
print("Precision:", round(precision_score(y_test, pred, zero_division=0), 3))
print("Recall:", round(recall_score(y_test, pred, zero_division=0), 3))