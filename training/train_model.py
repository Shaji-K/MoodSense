import pandas as pd
import pickle
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.multiclass import OneVsRestClassifier
from sklearn.pipeline import Pipeline
from sklearn.metrics import classification_report

# Load data
df = pd.read_csv("emotion_data.csv")
X = df["text"]
y = df["label"]

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

# Create a pipeline: TF-IDF + Logistic Regression with OneVsRest for multiclass
pipeline = Pipeline([
    ('tfidf', TfidfVectorizer(max_features=5000, ngram_range=(1,2))),
    ('clf', OneVsRestClassifier(LogisticRegression(C=1.0, solver='liblinear', max_iter=1000)))
])

# Train
pipeline.fit(X_train, y_train)

# Evaluate on test set
y_pred = pipeline.predict(X_test)
print(classification_report(y_test, y_pred, target_names=['sadness','joy','love','anger','fear','surprise']))

# Save model
with open("model.pkl", "wb") as f:
    pickle.dump(pipeline, f)

print("Model saved as model.pkl")