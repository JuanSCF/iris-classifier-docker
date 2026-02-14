import json

import numpy as np
from skl2onnx import to_onnx
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

iris = load_iris()
X, y = iris.data, iris.target
X = X.astype(np.float32)
X_train, X_test, y_train, y_test = train_test_split(X, y)
clr = RandomForestClassifier()
clr.fit(X_train, y_train)

# Accuracy
y_pred = clr.predict(X_test)
acc = accuracy_score(y_test, y_pred)
# print(f"Accuracy: {acc}")
print(f"Accuracy: {acc * 100:.2f}%")

onx = to_onnx(clr, X[:1])
with open("model_artifacts/rf_iris.onnx", "wb") as f:
    f.write(onx.SerializeToString())

sample_payload = {"data": X_test.tolist()}
with open("sample_payload.json", "w") as f:
    json.dump(sample_payload, f)


with open("metrics.json", "w") as f:
    json.dump({"accuracy": acc}, f)
