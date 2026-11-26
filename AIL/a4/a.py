import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier
from sklearn.semi_supervised import SelfTrainingClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# 1. Load the labeled dataset (Health records: Breast Cancer diagnosis)
data = load_breast_cancer()
X, y = data.data, data.target

# 2. Split into 80% training and 20% testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Feature scaling (helps distance/probability-based models perform better)
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# ==========================================
# MODEL 1: Supervised Learning (Decision Tree)
# ==========================================
sup_model = DecisionTreeClassifier(random_state=42)
sup_model.fit(X_train, y_train)
y_pred_sup = sup_model.predict(X_test)
acc_sup = accuracy_score(y_test, y_pred_sup)

# ==========================================
# MODEL 2: Semi-Supervised Learning (Self-Training)
# ==========================================
# Simulate real-world scenario where 70% of training labels are missing (-1)
rng = np.random.RandomState(42)
y_train_semi = np.copy(y_train)
unlabeled_mask = rng.rand(len(y_train)) < 0.70
y_train_semi[unlabeled_mask] = -1  # -1 tells sklearn the sample is unlabeled

# Base classifier wrapped inside SelfTrainingClassifier
base_dt = DecisionTreeClassifier(random_state=42)
semi_model = SelfTrainingClassifier(base_dt, threshold=0.8)
semi_model.fit(X_train, y_train_semi)
y_pred_semi = semi_model.predict(X_test)
acc_semi = accuracy_score(y_test, y_pred_semi)

# ==========================================
# MODEL 3: Ensemble Learning (Random Forest)
# ==========================================
ens_model = RandomForestClassifier(n_estimators=100, random_state=42)
ens_model.fit(X_train, y_train)
y_pred_ens = ens_model.predict(X_test)
acc_ens = accuracy_score(y_test, y_pred_ens)

# ==========================================
# 4. Evaluate and Compare Performance
# ==========================================
print("--- Model Accuracy Comparison ---")
print(f"1. Supervised (Decision Tree):        {acc_sup * 100:.2f}%")
print(f"2. Semi-Supervised (Self-Training):   {acc_semi * 100:.2f}%")
print(f"3. Ensemble (Random Forest):          {acc_ens * 100:.2f}%\n")

print("--- Detailed Report (Ensemble Model) ---")
print(classification_report(y_test, y_pred_ens, target_names=data.target_names))