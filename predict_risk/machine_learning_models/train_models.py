"""Retrain the four heart disease classifiers and StandardScaler from HealthData.csv.

Preserves the original 13-feature Cleveland UCI dataset preprocessing:
1. Mean imputation on columns 11:13 (`ca` and `thal`), which contain missing values.
2. Stratified train/test split (75% train, 25% test, random_state=0).
3. Feature standardization using StandardScaler fitted on the training set.
4. Training SVC (RBF), Logistic Regression, Gaussian Naive Bayes, and Decision Tree (entropy).
"""

from pathlib import Path
import joblib
import numpy as np
import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier

FEATURE_COLUMNS = [
    "age",
    "sex",
    "cp",
    "trestbps",
    "chol",
    "fbs",
    "restecg",
    "thalach",
    "exang",
    "oldpeak",
    "slope",
    "ca",
    "thal",
]


def train_and_save() -> None:
    base_dir = Path(__file__).resolve().parent
    dataset_path = base_dir / "HealthData.csv"
    production_dir = base_dir.parent / "production"
    production_dir.mkdir(parents=True, exist_ok=True)

    dataset = pd.read_csv(dataset_path)
    X = dataset[FEATURE_COLUMNS].values.astype(float)
    y = dataset["num"].values.astype(int)

    # Match original preprocessing: impute missing values in `ca` and `thal` (indices 11 and 12)
    imputer = SimpleImputer(missing_values=np.nan, strategy="mean")
    X[:, 11:13] = imputer.fit_transform(X[:, 11:13])

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=0, stratify=y
    )

    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    models = {
        "svc_model.pkl": SVC(kernel="rbf", random_state=0),
        "Logistic_regression_model.pkl": LogisticRegression(random_state=0, max_iter=1000),
        "naive_bayes_model.pkl": GaussianNB(),
        "decision_tree_model.pkl": DecisionTreeClassifier(criterion="entropy", random_state=0),
    }

    scaler_path = production_dir / "standard_scalar.pkl"
    joblib.dump(scaler, scaler_path)
    print(f"Saved scaler -> {scaler_path}")

    for filename, model in models.items():
        model.fit(X_train_scaled, y_train)
        y_pred = model.predict(X_test_scaled)
        acc = accuracy_score(y_test, y_pred)
        model_path = production_dir / filename
        joblib.dump(model, model_path)
        print(f"\nSaved {filename} -> {model_path} | Test Accuracy: {acc:.4f}")
        print(classification_report(y_test, y_pred, digits=4))


if __name__ == "__main__":
    train_and_save()
