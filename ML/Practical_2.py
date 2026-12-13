import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# Load data and identify its binary target column.
df = pd.read_csv("emails.csv")
target_names = ["prediction", "label", "spam", "class"]
target = next((c for c in df.columns if c.lower() in target_names), df.columns[-1])
y = df[target]
if y.dtype == "object":
    labels = y.str.strip().str.lower().map({"normal": 0, "not spam": 0, "ham": 0, "abnormal": 1, "spam": 1})
    y = labels.fillna(pd.to_numeric(y, errors="coerce"))
y = pd.to_numeric(y, errors="coerce")
keep = y.notna()
# This dataset uses 0 for Normal and positive values for Spam.
y = (y[keep] > 0).astype(int)
X = df.loc[keep].drop(columns=[target])
X = X.drop(columns=[c for c in X.columns if c.lower() in ["email no.", "email_no", "email"]], errors="ignore")
X = X.select_dtypes(include="number").fillna(0)
print("Target column:", target)
print("0 = Normal, 1 = Spam")

# Split data; scaling is included in each model pipeline.
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
models = {
    "KNN": make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=5)),
    "SVM": make_pipeline(StandardScaler(), SVC(kernel="rbf"))
}

# Compare accuracy, confusion matrix, and class-wise scores.
for name, model in models.items():
    model.fit(X_train, y_train)
    pred = model.predict(X_test)
    print(f"\n{name} accuracy: {accuracy_score(y_test, pred):.3f}")
    print("Confusion matrix:\n", confusion_matrix(y_test, pred))
    print(classification_report(y_test, pred, target_names=["Normal", "Spam"], zero_division=0))