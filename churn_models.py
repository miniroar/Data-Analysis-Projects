"""Predict telecom customer churn and compare four classification models.
Data: IBM Telco Customer Churn sample dataset."""
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import GradientBoostingClassifier, RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, roc_auc_score
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.tree import DecisionTreeClassifier

df = pd.read_csv("telco_churn.csv")
df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce").fillna(0)
y = (df["Churn"] == "Yes").astype(int)
X = df.drop(columns=["customerID", "Churn"])
num = ["SeniorCitizen", "tenure", "MonthlyCharges", "TotalCharges"]
cat = [c for c in X.columns if c not in num]
prep = ColumnTransformer([("num", StandardScaler(), num),
                          ("cat", OneHotEncoder(handle_unknown="ignore"), cat)])

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42)
models = {
    "Logistic Regression": LogisticRegression(max_iter=1000),
    "Decision Tree": DecisionTreeClassifier(max_depth=5, random_state=42),
    "Random Forest": RandomForestClassifier(n_estimators=300, min_samples_leaf=5, random_state=42),
    "Gradient Boosting": GradientBoostingClassifier(random_state=42),
}
# Choose the model by cross-validation on training data only
cv = {}
for name, model in models.items():
    cv[name] = cross_val_score(make_pipeline(prep, model), X_train, y_train,
                               cv=5, scoring="roc_auc").mean()
    print(f"{name}: CV ROC-AUC {cv[name]:.3f}")
best = max(cv, key=cv.get)
pipe = make_pipeline(prep, models[best]).fit(X_train, y_train)
print(f"{len(df)} customers. Best model: {best}")
print(f"Test ROC-AUC: {roc_auc_score(y_test, pipe.predict_proba(X_test)[:, 1]):.3f}")
print(classification_report(y_test, pipe.predict(X_test)))
