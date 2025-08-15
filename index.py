# index.py
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.metrics import accuracy_score, classification_report
import matplotlib.pyplot as plt

# Step 1: Load dataset
df = pd.read_csv("bank.csv", sep=";")
print("\n✅ Dataset Loaded Successfully")
print(df.head(), "\n")

# Step 2: Encode categorical variables
df_encoded = pd.get_dummies(df, drop_first=True)

# Step 3: Define Features (X) and Target (y)
X = df_encoded.drop("y_yes", axis=1)
y = df_encoded["y_yes"]

# Step 4: Train-Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Step 5: Train Decision Tree Model
clf = DecisionTreeClassifier(criterion="entropy", random_state=42)
clf.fit(X_train, y_train)

# Step 6: Make Predictions
y_pred = clf.predict(X_test)

# Step 7: Evaluation
accuracy = accuracy_score(y_test, y_pred) * 100
print(f"🎯 Model Accuracy: {accuracy:.2f}%\n")
print(" Classification Report:\n", classification_report(y_test, y_pred))

# Step 8: Visualize Decision Tree
plt.figure(figsize=(18, 10))
plot_tree(
    clf,
    filled=True,
    feature_names=X.columns,
    class_names=["No", "Yes"],
    rounded=True,
    fontsize=8
)
plt.title("Decision Tree - Bank Marketing Dataset", fontsize=14)
plt.show()
