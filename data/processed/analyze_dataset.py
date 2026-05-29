import pandas as pd

# Load dataset
df = pd.read_csv("data/raw_logs/apt_dataset.csv")

# Show first 5 rows
print("First 5 rows:\n")
print(df.head())

# Dataset info
print("\nDataset Info:\n")
print(df.info())

# Basic statistics
print("\nStatistics:\n")
print(df.describe())

# Count attackers vs normal users
print("\nAttacker Distribution:\n")
print(df["is_attacker"].value_counts())