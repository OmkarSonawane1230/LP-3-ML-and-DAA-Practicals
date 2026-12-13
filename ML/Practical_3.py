import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# Load data, remove identifier columns, and separate the target.
df = pd.read_csv("Churn_Modelling.csv").dropna(subset=["Exited"])
drop_cols = [c for c in ["RowNumber", "CustomerId", "Surname"] if c in df.columns]
X = df.drop(columns=drop_cols + ["Exited"])
y = df["Exited"].astype(int)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
numeric_cols = X.select_dtypes(include="number").columns
categorical_cols = X.select_dtypes(exclude="number").columns
print("Rows:", len(df), "| Features:", X.shape[1], "| Churn rate:", round(y.mean(), 3))

# Scale numeric columns and one-hot encode categorical columns.
preprocess = ColumnTransformer([
    ("numbers", StandardScaler(), numeric_cols),
    ("categories", OneHotEncoder(handle_unknown="ignore"), categorical_cols)
])
# Early stopping and alpha regularization help reduce overfitting.
model = Pipeline([
    ("preprocess", preprocess),
    ("network", MLPClassifier(hidden_layer_sizes=(32, 16), activation="relu",
                               alpha=0.001, early_stopping=True, max_iter=300,
                               random_state=42))
])
model.fit(X_train, y_train)

# Evaluate the improved neural network.
pred = model.predict(X_test)
print("Accuracy:", round(accuracy_score(y_test, pred), 3))
print("Confusion matrix:\n", confusion_matrix(y_test, pred))
print(classification_report(y_test, pred, target_names=["Stayed", "Churned"], zero_division=0))
print("For further improvement, compare class balancing and hidden-layer sizes.")