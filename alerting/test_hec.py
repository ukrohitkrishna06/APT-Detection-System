import requests
import json


SPLUNK_HEC_URL = "https://localhost:8088/services/collector"
SPLUNK_TOKEN = "24d46dd7-aeea-4f4b-9d97-f1c6b71a714b"

headers = {
    "Authorization": f"Splunk {SPLUNK_TOKEN}"
}

data = {
    "event": {
        "user": "user1",
        "lstm_score": 0.913,
        "anomaly_score": 1.0,
        "apt_score": 0.939,
        "risk_level": "high",
        "mitre_stages": [
            "Initial Access",
            "Execution",
            "Privilege Escalation",
            "Lateral Movement"
        ]
    },
    "sourcetype": "apt_detection"
}

response = requests.post(
    SPLUNK_HEC_URL,
    headers=headers,
    data=json.dumps(data),
    verify=False
)

print("Status Code:", response.status_code)
print("Response:", response.text)
