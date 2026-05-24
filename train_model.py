import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import pickle

# Load dataset
data = pd.read_csv("/root/attack_dataset.csv",
                   sep=",",
                   names=["payload","label"],
                   engine="python",
                   on_bad_lines="skip")
data = data.dropna()
data["label"] = data["label"].astype(int)

X = data["payload"]
y = data["label"]

# Convert text to numeric features
vectorizer = TfidfVectorizer()
X_vec = vectorizer.fit_transform(X)

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X_vec, y, test_size=0.2, random_state=42
)

# Train model
model = LogisticRegression()
model.fit(X_train, y_train)

# Evaluate
accuracy = model.score(X_test, y_test)
print("Model Accuracy:", accuracy)

# Save model
pickle.dump(model, open("attack_detection_model.pkl", "wb"))
pickle.dump(vectorizer, open("vectorizer.pkl", "wb"))
