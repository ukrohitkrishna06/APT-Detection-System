import numpy as np
import pandas as pd
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from tensorflow.keras.models import load_model
from mitre_mapping.map_mitre import map_to_mitre
from alerting.simulate_splunk import simulate_splunk



# Load models
lstm_model = load_model("models/lstm_model/apt_lstm_model.keras")
autoencoder = load_model("models/autoencoder/apt_autoencoder.keras")

# Load dataset
df = pd.read_csv("data/processed/weekly_features.csv")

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

# Prepare sequence for one user
user = df["username"].unique()[0]  # test with first user
user_data = df[df["username"] == user].sort_values(by="week")

sequence = user_data[feature_columns].values
sequence = np.expand_dims(sequence, axis=0)  # shape (1, weeks, features)

# LSTM prediction
lstm_score = lstm_model.predict(sequence)[0][0]

# Autoencoder anomaly score
flat_data = user_data[feature_columns].values
reconstructed = autoencoder.predict(flat_data)

mse = np.mean(np.power(flat_data - reconstructed, 2), axis=1)
anomaly_score = np.mean(mse)

# Normalize anomaly score (simple scaling)
anomaly_score = min(anomaly_score, 1.0)

# Final APT score
apt_score = 0.7 * lstm_score + 0.3 * anomaly_score

print(f"User: {user}")
print(f"LSTM Score: {lstm_score:.3f}")
print(f"Anomaly Score: {anomaly_score:.3f}")
print(f"Final APT Score: {apt_score:.3f}")

# Decision
if apt_score > 0.7:
    print("🚨 High Risk: APT Detected")
elif apt_score > 0.4:
    print("⚠️ Suspicious Activity")
else:
    print("✅ Normal Behavior")

# Map to MITRE stages
# Get latest week's features
latest_features = user_data.iloc[-1].to_dict()

mitre_stages = map_to_mitre(latest_features)

print("MITRE ATT&CK Stages Detected:", mitre_stages)


event = {
    "user": user,
    "lstm_score": float(lstm_score),
    "anomaly_score": float(anomaly_score),
    "apt_score": float(apt_score),
    "risk_level": "high" if apt_score > 0.7 else "medium",
    "mitre_stages": mitre_stages,

    # ✅ ADD THIS PROPERLY
    "features": {
    "failed_login_count": float(latest_features.get("failed_login_count", 0)),
    "lateral_movement_score": float(latest_features.get("lateral_movement_score", 0)),
    "privilege_escalations": float(latest_features.get("privilege_escalations", 0))
}
}
print("LATEST FEATURES:", latest_features)
print("EVENT:", event)
print("EVENT SENT TO SPLUNK:", event)

simulate_splunk(event)