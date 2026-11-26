
# SUPERVISED, SEMI-SUPERVISED AND ENSEMBLE LEARNING

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.preprocessing import StandardScaler,LabelEncoder
from sklearn.model_selection import train_test_split

from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.semi_supervised import SelfTrainingClassifier
from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix
)


# STEP 1: LOAD DATASET

data = pd.read_csv("customer_churn_assignment.csv")

print("Dataset Loaded Successfully")
print(data.head())


# STEP 2: REMOVE CUSTOMER ID

data = data.drop("CustomerID", axis=1)


# STEP 3: SEPARATE FEATURES AND TARGET

x = data.drop("Churn", axis=1)
# y = data["Churn"].map({"Yes": 1, "No": 0})
y=data['Churn']
le=LabelEncoder()
y=le.fit_transform(y)

# STEP 4: CONVERT CATEGORICAL DATA INTO NUMBERS

x = pd.get_dummies(x, drop_first=True)


# STEP 5: SPLIT DATASET

x_train, x_test, y_train, y_test = train_test_split(
    x, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)


# STEP 6: FEATURE SCALING

sc = StandardScaler()

x_train = sc.fit_transform(x_train)
x_test = sc.transform(x_test)


# ==========================================
# 1. SUPERVISED LEARNING - DECISION TREE
# ==========================================

dc = DecisionTreeClassifier(random_state=42)

dc.fit(x_train, y_train)

pred1 = dc.predict(x_test)

ac1 = accuracy_score(y_test, pred1)


# ==========================================
# 2. SEMI-SUPERVISED LEARNING
# ==========================================

rando = np.random.RandomState(42)

# y_semi = y_train.to_numpy().copy()
y_semi = y_train.copy()

ind = rando.rand(len(y_semi)) < 0.5

y_semi[ind] = -1

ss = SelfTrainingClassifier(
    DecisionTreeClassifier(random_state=42)
)

ss.fit(x_train, y_semi)

pred2 = ss.predict(x_test)

ac2 = accuracy_score(y_test, pred2)


# ==========================================
# 3. ENSEMBLE LEARNING - RANDOM FOREST
# ==========================================

rf = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

rf.fit(x_train, y_train)

pred3 = rf.predict(x_test)

ac3 = accuracy_score(y_test, pred3)


# ==========================================
# 4. PERFORMANCE METRICS
# ==========================================

def calculate_metrics(y_test, pred):

    accuracy = accuracy_score(y_test, pred)

    precision = precision_score(
        y_test, pred, zero_division=0
    )

    recall = recall_score(
        y_test, pred, zero_division=0
    )

    f1 = f1_score(
        y_test, pred, zero_division=0
    )

    return accuracy, precision, recall, f1


# Calculate metrics for all models

m1 = calculate_metrics(y_test, pred1)
m2 = calculate_metrics(y_test, pred2)
m3 = calculate_metrics(y_test, pred3)


print("\n========== PERFORMANCE COMPARISON ==========")

print("\nSUPERVISED LEARNING")
print("Accuracy :", m1[0] * 100)
print("Precision:", m1[1] * 100)
print("Recall   :", m1[2] * 100)
print("F1 Score :", m1[3] * 100)


print("\nSEMI-SUPERVISED LEARNING")
print("Accuracy :", m2[0] * 100)
print("Precision:", m2[1] * 100)
print("Recall   :", m2[2] * 100)
print("F1 Score :", m2[3] * 100)


print("\nENSEMBLE LEARNING")
print("Accuracy :", m3[0] * 100)
print("Precision:", m3[1] * 100)
print("Recall   :", m3[2] * 100)
print("F1 Score :", m3[3] * 100)


# ==========================================
# 5. CONFUSION MATRIX - DECISION TREE
# ==========================================

cm1 = confusion_matrix(y_test, pred1)

plt.figure(figsize=(5, 4))

sns.heatmap(
    cm1,
    annot=True,
    fmt='d',
    cmap='Blues',
    # xticklabels=['No Churn', 'Churn'],
    # yticklabels=['No Churn', 'Churn']
)

plt.title("Decision Tree Confusion Matrix")
plt.xlabel("Predicted")
plt.ylabel("Actual")

plt.show()


# ==========================================
# 6. CONFUSION MATRIX - SEMI-SUPERVISED
# ==========================================

cm2 = confusion_matrix(y_test, pred2)

plt.figure(figsize=(5, 4))

sns.heatmap(
    cm2,
    annot=True,
    fmt='d',
    cmap='Greens',
    xticklabels=['No Churn', 'Churn'],
    yticklabels=['No Churn', 'Churn']
)

plt.title("Semi-Supervised Confusion Matrix")
plt.xlabel("Predicted")
plt.ylabel("Actual")

plt.show()


# ==========================================
# 7. CONFUSION MATRIX - RANDOM FOREST
# ==========================================

cm3 = confusion_matrix(y_test, pred3)

plt.figure(figsize=(5, 4))

sns.heatmap(
    cm3,
    annot=True,
    fmt='d',
    cmap='Oranges',
    xticklabels=['No Churn', 'Churn'],
    yticklabels=['No Churn', 'Churn']
)

plt.title("Random Forest Confusion Matrix")
plt.xlabel("Predicted")
plt.ylabel("Actual")

plt.show()


# ==========================================
# 8. DECISION TREE VISUALIZATION
# ==========================================

plt.figure(figsize=(20, 10))

plot_tree(
    dc,
    filled=True,
    feature_names=x.columns,
    class_names=['No Churn', 'Churn'],
    rounded=True,
    # max_depth=3
)

plt.title("Decision Tree Visualization")

plt.show()


# ==========================================
# 9. ACCURACY COMPARISON GRAPH
# ==========================================

models = [
    "Decision Tree",
    "Self Training",
    "Random Forest"
]

accuracies = [
    ac1 * 100,
    ac2 * 100,
    ac3 * 100
]

plt.figure(figsize=(7, 5))

plt.bar(models, accuracies)

plt.title("Accuracy Comparison")
plt.xlabel("Machine Learning Models")
plt.ylabel("Accuracy (%)")

# plt.ylim(0, 100)

plt.show()


# ==========================================
# 10. ALL METRICS COMPARISON
# ==========================================

comparison = pd.DataFrame(
    [m1, m2, m3],
    columns=["Accuracy", "Precision", "Recall", "F1 Score"],
    index=["Decision Tree", "Self Training", "Random Forest"]
)

print("\n========== FINAL COMPARISON ==========")

print((comparison * 100).round(2))
