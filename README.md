# APT Detection System using LSTM, Autoencoder, MITRE ATT&CK and Splunk

## Overview

This project presents an AI-driven Advanced Persistent Threat (APT) Detection System that combines machine learning, threat intelligence mapping, and Security Information and Event Management (SIEM) capabilities.

The system analyzes user behavioral patterns and anomaly indicators to identify potential APT activities. Detection results are mapped to MITRE ATT&CK stages and visualized through Splunk dashboards with automated alerting.

---

## Project Architecture

```text
Security Logs
      ↓
Feature Engineering
      ↓
+------------------+
|      LSTM        |
| Behavioral Model |
+------------------+
      ↓

+------------------+
|   Autoencoder    |
| Anomaly Detector |
+------------------+
      ↓

APT Score Calculation

APT Score =
0.7 × LSTM Score +
0.3 × Autoencoder Score

      ↓

MITRE ATT&CK Mapping
      ↓

Splunk Dashboard
      ↓

Alert Generation
```

---

## Features

* APT Detection using Machine Learning
* Behavioral Analysis using LSTM
* Anomaly Detection using Autoencoder
* Hybrid Risk Scoring Mechanism
* MITRE ATT&CK Technique Mapping
* Splunk Dashboard Visualization
* Automated Security Alerting
* Confusion Matrix Evaluation
* Synthetic Attack Simulation

---

## Technologies Used

### Programming

* Python 3.12

### Machine Learning

* TensorFlow
* Keras
* Scikit-learn
* NumPy
* Pandas

### Security & Monitoring

* Splunk Enterprise
* Splunk HTTP Event Collector (HEC)
* MITRE ATT&CK Framework

### Visualization

* Matplotlib
* Splunk Dashboards

---

## Dataset

The project uses a synthetic cybersecurity dataset containing:

* Failed Login Count
* New Source IP Addresses
* New Processes Started
* Rare Domain Queries
* Privilege Escalations
* Lateral Movement Score
* PowerShell Execution Count
* Beaconing Score
* Process Tree Changes

Target Label:

* 0 = Normal User
* 1 = Attacker

---

## Machine Learning Models

### LSTM Model

The Long Short-Term Memory (LSTM) network is used to learn temporal and sequential behavioral patterns of users across multiple time windows.

Purpose:

* Detect long-term attack progression
* Identify behavioral anomalies over time

---

### Autoencoder Model

The Autoencoder learns normal behavior patterns and identifies anomalies using reconstruction error.

Purpose:

* Detect unusual activities
* Identify deviations from baseline behavior

---

## Hybrid APT Scoring

The final risk score is calculated using:

APT Score = 0.7 × LSTM Score + 0.3 × Autoencoder Score

Where:

* LSTM contributes behavioral intelligence
* Autoencoder contributes anomaly intelligence

Risk Levels:

| Score Range | Risk Level |
| ----------- | ---------- |
| > 0.7       | High       |
| 0.4 – 0.7   | Medium     |
| < 0.4       | Low        |

---

## MITRE ATT&CK Mapping

Detected activities are mapped to MITRE ATT&CK stages including:

* Initial Access
* Execution
* Privilege Escalation
* Lateral Movement

This enables analysts to understand attack progression and adversary behavior.

---

## Splunk Integration

The system sends detection results to Splunk using HTTP Event Collector (HEC).

Visualizations include:

* APT Risk Distribution
* MITRE ATT&CK Stage Distribution
* Behavioral Feature Insights
* Alert Monitoring

---

## Evaluation Metrics

The models are evaluated using:

* Accuracy
* Confusion Matrix
* True Positives (TP)
* True Negatives (TN)
* False Positives (FP)
* False Negatives (FN)

---

## Project Structure

```text
APT-Detection-System/
│
├── alerting/
│   ├── apt_scoring.py
│   ├── simulate_splunk.py
│   └── fake_log_generator.py
│
├── data/
│
├── evaluation/
│
├── feature_engineering/
│
├── mitre_mapping/
│
├── models/
│   ├── lstm_model/
│   └── autoencoder/
│
└── README.md
```

---

## Running the Project

### Train Models

```bash
python models/lstm_model/train_lstm.py
python models/autoencoder/train_autoencoder.py
```

### Run APT Detection

```bash
python alerting/apt_scoring.py
```

### Generate Simulated Logs

```bash
python alerting/fake_log_generator.py
```

---

## Future Enhancements

* Real-time Streaming with Kafka
* SOAR Integration
* Threat Intelligence Feeds
* Multi-user Correlation Analysis
* Real Enterprise Log Support
* Advanced MITRE ATT&CK Coverage

---

## Author

U K Rohit Krishna

MSc Computer Science with specialization in Cyber Security

APT AI/ML MODEL FOR DETECTION AND RESPONSE
