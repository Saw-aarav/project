# ------------------------------------------
# MNIST Handwritten Digit Recognition (KNN)
# ------------------------------------------

import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.datasets import fetch_openml
import matplotlib.pyplot as plt
import seaborn as sns

# Step 1: Load MNIST Dataset
print("⏳ Loading MNIST dataset...")
mnist = fetch_openml("mnist_784", version=1)
X = mnist.data
y = mnist.target.astype('int')

print("✔ Dataset Loaded!")
print("Shape:", X.shape)

# Step 2: Normalize pixel values (0–255 → 0–1)
X = X / 255.0

# Step 3: Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("Training Samples:", X_train.shape)
print("Testing Samples:", X_test.shape)

# Step 4: Build KNN Model
knn = KNeighborsClassifier(n_neighbors=5)

print("⏳ Training KNN model...")
knn.fit(X_train, y_train)
print("✔ Training done!")

# Step 5: Prediction
y_pred = knn.predict(X_test)

# Step 6: Accuracy
acc = accuracy_score(y_test, y_pred)
print(f"\n🎯 Model Accuracy: {acc*100:.2f}%")

# Step 7: Confusion Matrix
cm = confusion_matrix(y_test, y_pred)

plt.figure(figsize=(10, 8))
sns.heatmap(cm, annot=True, cmap="Blues", fmt='d')
plt.title("KNN Confusion Matrix on MNIST")
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.show()

# Step 8: Test with a random digit from test set
index = np.random.randint(0, len(X_test))
sample = X_test[index].reshape(1, -1)

pred_digit = knn.predict(sample)

plt.imshow(X_test[index].reshape(28, 28), cmap='gray')
plt.title(f"Model Prediction: {pred_digit[0]}")
plt.axis('off')
plt.show()