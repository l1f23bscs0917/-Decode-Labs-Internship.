import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# Load dataset
data = pd.read_csv("iris.csv")

# Separate features and target
X = data[["sepal_length", "sepal_width", "petal_length", "petal_width"]]
y = data["species"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Create KNN model
model = KNeighborsClassifier(n_neighbors=5)

# Train model
model.fit(X_train, y_train)

# Make predictions
y_pred = model.predict(X_test)

# Accuracy
accuracy = accuracy_score(y_test, y_pred)
# Visualization
plt.figure(figsize=(8, 6))

plt.scatter(
    data["sepal_length"],
    data["petal_length"],
    c=data["petal_width"]
)

plt.xlabel("Sepal Length")
plt.ylabel("Petal Length")
plt.title("Iris Dataset Classification Visualization")

new_flower = pd.DataFrame(
    [[5.1, 3.5, 1.4, 0.2]],
    columns=["sepal_length", "sepal_width", "petal_length", "petal_width"]
)

prediction = model.predict(new_flower)

print("\n===== New Flower Prediction =====")
print("Predicted Species:", prediction[0])

plt.show()

print("===== AI Classification Project =====")
print("Total Dataset:", len(data))
print("Training Data:", len(X_train))
print("Testing Data:", len(X_test))
print("Accuracy:", accuracy * 100, "%")

# Confusion Matrix
print("\n===== Confusion Matrix =====")
print(confusion_matrix(y_test, y_pred))

# Classification Report
print("\n===== Classification Report =====")
print(classification_report(y_test, y_pred))