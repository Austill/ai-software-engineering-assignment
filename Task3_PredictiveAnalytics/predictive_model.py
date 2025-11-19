import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, f1_score

# Load dataset
df = pd.read_csv("breast_cancer.csv")

# Prepare data
X = df.drop("diagnosis", axis=1)
y = df["diagnosis"].map({"M": 2, "B": 1})

# Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Train
model = RandomForestClassifier()
model.fit(X_train, y_train)

# Predict
y_pred = model.predict(X_test)

# Metrics
accuracy = accuracy_score(y_test, y_pred)
f1 = f1_score(y_test, y_pred, average="weighted")

# Save metrics
with open("metrics.txt", "w") as f:
    f.write(f"Accuracy: {accuracy}\n")
    f.write(f"F1 Score: {f1}\n")

print("Done. Metrics written to metrics.txt")
