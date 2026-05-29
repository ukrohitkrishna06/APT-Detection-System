import numpy as np
import pandas as pd
from tensorflow.keras.models import Model
from tensorflow.keras.layers import Input, Dense
from sklearn.model_selection import train_test_split

# Load dataset
df = pd.read_csv("data/processed/weekly_features_large.csv")

# Use only NORMAL data for training
df_normal = df[df["is_attacker"] == 0]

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

X = df_normal[feature_columns].values

# Train-test split
X_train, X_test = train_test_split(X, test_size=0.2, random_state=42)

# Autoencoder model
input_dim = X.shape[1]

input_layer = Input(shape=(input_dim,))
encoded = Dense(6, activation="relu")(input_layer)
decoded = Dense(input_dim, activation="linear")(encoded)

autoencoder = Model(inputs=input_layer, outputs=decoded)

# Compile
autoencoder.compile(optimizer="adam", loss="mse")

# Train
autoencoder.fit(X_train, X_train,
                epochs=20,
                batch_size=8,
                validation_data=(X_test, X_test))

# Save model
autoencoder.save("models/autoencoder/apt_autoencoder.keras")

print("Autoencoder trained & saved ✅")