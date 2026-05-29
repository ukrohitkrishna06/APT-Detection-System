# import pandas as pd

# # Load dataset
# df = pd.read_csv("D:\\APT-Detection-System\\apt_dataset.csv")

# # Sort by user and week
# df = df.sort_values(by=["username", "week"])

# # Features to use
# feature_columns = [
#     "failed_login_count",
#     "new_source_ips",
#     "new_processes_started",
#     "rare_domain_queries",
#     "privilege_escalations",
#     "lateral_movement_score",
#     "powershell_exec_count",
#     "beaconing_score",
#     "process_tree_change"
# ]

# sequences = []
# labels = []

# # Group by user
# for user, group in df.groupby("username"):
    
#     group = group.sort_values(by="week")
    
#     seq = group[feature_columns].values
#     label = group["is_attacker"].max()  # if any week is attacker → attacker
    
#     sequences.append(seq)
#     labels.append(label)

# print(f"Total sequences: {len(sequences)}")
# print(f"Sequence shape (one user): {sequences[0].shape}")

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split

# Load dataset
df = pd.read_csv("data/raw_logs/apt_dataset.csv")

# Sort data
df = df.sort_values(by=["username", "week"])

# Feature columns
feature_columns = [
    "failed_login_count",
    "new_source_ips",
    "new_processes_started",
    "rare_domain_queries",
    "privilege_escalations",
    "lateral_movement_score",
    "powershell_exec_count",
    "beaconing_score",
    "process_tree_change"
]

sequences = []
labels = []

# Group by user
for user, group in df.groupby("username"):
    group = group.sort_values(by="week")
    
    seq = group[feature_columns].values
    label = group["is_attacker"].max()
    
    sequences.append(seq)
    labels.append(label)

# Convert to NumPy arrays
X = np.array(sequences)
y = np.array(labels)

print("Shape of X:", X.shape)  # (users, weeks, features)
print("Shape of y:", y.shape)

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("\nTrain/Test Split:")
print("X_train:", X_train.shape)
print("X_test:", X_test.shape)