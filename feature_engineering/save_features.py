import pandas as pd

# Load original dataset
df = pd.read_csv("data/raw_logs/apt_dataset.csv")

# Sort data
df = df.sort_values(by=["username", "week"])

# Select only feature columns + identifiers
feature_columns = [
    "username",
    "week",
    "failed_login_count",
    "new_source_ips",
    "new_processes_started",
    "rare_domain_queries",
    "privilege_escalations",
    "lateral_movement_score",
    "powershell_exec_count",
    "beaconing_score",
    "process_tree_change",
    "is_attacker"
]

features_df = df[feature_columns]

# Save to processed folder
features_df.to_csv("data/processed/weekly_features.csv", index=False)

print("Features saved successfully ✅")