import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, roc_auc_score, confusion_matrix,accuracy_score
import joblib

data = pd.read_csv("Telco_Cusomer_Churn.csv")
print(data)

#EDA
print(data.info())


print(data.isnull().sum())
data.drop("customerID", axis=1)

data["TotalCharges"] = pd.to_numeric(data["TotalCharges"], errors='coerce')
data["TotalCharges"].fillna(data["TotalCharges"].median(), inplace=True)

data["Churn"] = data["Churn"].map({"Yes":1, "No":0})

data = pd.get_dummies(data, drop_first=True)

print(data.isnull().sum())


x = data.drop("Churn", axis=1)
y = data["Churn"]

x_train, x_test, y_train, y_test = train_test_split(x,y,test_size=0.2, random_state=42, stratify=y)
rf = RandomForestClassifier(n_estimators=200, random_state=42)
rf.fit(x_train, y_train)

y_pred = rf.predict(x_test)
y_prob = rf.predict_proba(x_test)[:,1]


cm = pd.DataFrame(
    confusion_matrix(y_test, y_pred),
    index=["Actual: Not Churn", "Actual: Churn"],
    columns=["Predicted: Not Churn", "Predicted: Churn"]
)
print(cm)
print(classification_report(y_test, y_pred))
print("ROC-AUC:", roc_auc_score(y_test, y_prob))


importance = pd.Series(
    rf.feature_importances_, index=x.columns
).sort_values(ascending=False)

importance.head(10)

y_pred_03 = (y_prob >= 0.3).astype(int)
cm_03 = pd.DataFrame(
    confusion_matrix(y_test, y_pred_03),
    index=["Actual: Not Churn", "Actual: Churn"],
    columns=["Predicted: Not Churn", "Predicted: Churn"]
)

print(cm_03)

print("Threshold = 0.3")
print(confusion_matrix(y_test, y_pred_03))


joblib.dump(rf, "churn_model.pkl")
joblib.dump(x.columns.tolist(), "model_columns.pkl")