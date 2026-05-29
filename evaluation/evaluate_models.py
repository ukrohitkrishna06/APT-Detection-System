import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.metrics import (
    confusion_matrix,
    ConfusionMatrixDisplay,
    accuracy_score
)

from tensorflow.keras.models import load_model


# =========================
# LOAD DATASET
# =========================

df = pd.read_csv("data/processed/weekly_features_large.csv")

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

# =========================
# LOAD MODELS
# =========================

lstm_model = load_model(
    "models/lstm_model/apt_lstm_model.keras"
)

autoencoder = load_model(
    "models/autoencoder/apt_autoencoder.keras"
)

# =========================
# STORAGE
# =========================

y_true = []

lstm_predictions = []
auto_predictions = []
hybrid_predictions = []

# =========================
# LOOP THROUGH USERS
# =========================

for user in df["username"].unique():

    user_data = df[df["username"] == user]

    X = user_data[feature_columns].values

    # TRUE LABEL
    actual = int(user_data["is_attacker"].iloc[0])

    y_true.append(actual)

    # =========================
    # LSTM
    # =========================

    sequence = np.expand_dims(X, axis=0)

    lstm_score = lstm_model.predict(
        sequence,
        verbose=0
    )[0][0]

    lstm_pred = 1 if lstm_score > 0.6 else 0

    lstm_predictions.append(lstm_pred)

    # =========================
    # AUTOENCODER
    # =========================

    reconstructed = autoencoder.predict(
        X,
        verbose=0
    )

    mse = np.mean(
        np.power(X - reconstructed, 2),
        axis=1
    )

    anomaly_score = np.mean(mse)

    auto_pred = 1 if anomaly_score > 0.7 else 0

    auto_predictions.append(auto_pred)

    # =========================
    # HYBRID
    # =========================

    final_score = (
        0.7 * lstm_score
        + 0.3 * anomaly_score
    )

    hybrid_pred = 1 if final_score > 0.65 else 0

    hybrid_predictions.append(hybrid_pred)

# =====================================================
# FUNCTION
# =====================================================

def evaluate_model(y_true, y_pred, title):

    cm = confusion_matrix(y_true, y_pred)

    accuracy = accuracy_score(y_true, y_pred)

    print(f"\n{title}")
    print(cm)

    print("Accuracy:", accuracy)

    plt.figure(figsize=(6,5))

    disp = ConfusionMatrixDisplay(
        confusion_matrix=cm,
        display_labels=["Normal", "Attacker"]
    )

    disp.plot(cmap="Blues")

    plt.title(title)

    plt.show()

# =====================================================
# EVALUATION
# =====================================================

evaluate_model(
    y_true,
    lstm_predictions,
    "LSTM Confusion Matrix"
)

evaluate_model(
    y_true,
    auto_predictions,
    "Autoencoder Confusion Matrix"
)

evaluate_model(
    y_true,
    hybrid_predictions,
    "Hybrid Model Confusion Matrix"
)