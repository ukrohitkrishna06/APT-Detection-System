import numpy as np
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense, Input
from sklearn.model_selection import train_test_split
import pandas as pd

# Load dataset
df = pd.read_csv("data/processed/weekly_features_large.csv")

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

# Prepare sequences
for user, group in df.groupby("username"):
    group = group.sort_values(by="week")
    
    seq = group[feature_columns].values
    label = group["is_attacker"].max()
    
    sequences.append(seq)
    labels.append(label)

X = np.array(sequences)
y = np.array(labels)

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Build LSTM model


model = Sequential([
    Input(shape=(X.shape[1], X.shape[2])),
    LSTM(32),
    Dense(16, activation='relu'),
    Dense(1, activation='sigmoid')
])

# Compile model
model.compile(
    loss='binary_crossentropy',
    optimizer='adam',
    metrics=['accuracy']
)

# Train model
model.fit(X_train, y_train, epochs=10, batch_size=4)

# Evaluate
loss, accuracy = model.evaluate(X_test, y_test)

print("\nTest Accuracy:", accuracy)

model.save("models/lstm_model/apt_lstm_model.keras")
print("Model saved successfully ✅")