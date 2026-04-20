# training/download_dataset.py
import pandas as pd
from datasets import load_dataset

# Load the "emotion" dataset from Hugging Face (contains 6 emotions)
dataset = load_dataset("emotion")

# Convert training split to CSV
df = pd.DataFrame(dataset["train"])
df.to_csv("emotion_data.csv", index=False)
print("Dataset saved as emotion_data.csv")
print(df["label"].value_counts())  # check class distribution