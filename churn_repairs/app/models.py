# Imports
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
import warnings



# Data Import
df = pd.read_csv("C:/Users/The Employed/Documents/Personal Git/expert-system/churn_repairs/churn_data/WA_Fn-UseC_-Telco-Customer-Churn.csv")

# Drop Customer ID
df.drop(columns = ["customerID"], inplace = True)


# Separate Categorical and Numerical (handle Total Charges)

df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors = "coerce")


# Exclude the target (Churn) from the feature lists
features = [col for col in df.columns if col != "Churn"]

num_feat = ["TotalCharges", "tenure", "MonthlyCharges"]
cat_feat = [f for f in features if f not in num_feat]


# One-Hot Encoding + Imputation
from sklearn.preprocessing import OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.compose import ColumnTransformer

preprocessor = ColumnTransformer(
    transformers=[
        ('cat', OneHotEncoder(sparse_output=False, handle_unknown='ignore'), cat_feat),
        ('num', SimpleImputer(strategy='median'), num_feat)
    ]
)




# Modelling

from sklearn.model_selection import train_test_split

X = df.drop(columns=["Churn"])
y = df["Churn"].map({"No": 0, "Yes": 1})



X_train, X_test, y_train, y_test = train_test_split(X, y, test_size = 0.25, random_state = 77, stratify = y)




from sklearn.pipeline import Pipeline

rfc = Pipeline([
        ("prep", preprocessor),
        ("clf", RandomForestClassifier(n_estimators = 300, max_depth=None,
                                        random_state = 77))])
rfc.fit(X_train, y_train)

y_pred = rfc.predict(X_test)




# Accuracy

accuracy = accuracy_score(y_test, y_pred)
classification_rep = classification_report(y_test, y_pred)

print(f"Accuracy: {accuracy:.2f}")
print("\nClassification Report:\n", classification_rep)




import joblib

# Save the model to a file
joblib.dump(rfc, r"C:/Users/The Employed/Documents/Personal Git/expert-system/churn_repairs/artifacts/model_v1.joblib")

import json

with open(r"C:/Users/The Employed/Documents/Personal Git/expert-system/churn_repairs/artifacts/metrics.json", "w") as f:
  json.dump(accuracy, f, indent=4)


