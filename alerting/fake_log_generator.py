import requests
import json
import random
import urllib3
from datetime import datetime
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# 🔑 Your HEC details
SPLUNK_HEC_URL = "https://localhost:8088/services/collector"
SPLUNK_HEC_TOKEN = "24d46dd7-aeea-4f4b-9d97-f1c6b71a714b"

headers = {
    "Authorization": f"Splunk {SPLUNK_HEC_TOKEN}"
}

users = ["user1", "user2", "user3"]

mitre_options = [
    ["Initial Access"],
    ["Execution"],
    ["Privilege Escalation"],
    ["Lateral Movement"],
    ["Initial Access", "Execution"],
    ["Execution", "Privilege Escalation"],
    ["Lateral Movement", "Privilege Escalation"]
]

def generate_event():
    apt_score = round(random.uniform(0.2, 0.95), 3)

    if apt_score > 0.7:
        risk = "high"
    elif apt_score > 0.4:
        risk = "medium"
    else:
        risk = "low"

    return {
        "time": datetime.now().timestamp(),
        "event": {
            "user": random.choice(users),
            "lstm_score": round(random.uniform(0.5, 1.0), 3),
            "anomaly_score": round(random.uniform(0.5, 1.0), 3),
            "apt_score": apt_score,
            "risk_level": risk,
            "mitre_stages": random.choice(mitre_options),
            "features": {
                "failed_login_count": random.randint(0, 10),
                "lateral_movement_score": round(random.uniform(0, 1), 2),
                "privilege_escalations": random.randint(0, 3)
            }
        },
        "sourcetype": "apt_detection"
    }

def send_logs():
    for _ in range(10):
        data = generate_event()
        response = requests.post(
        SPLUNK_HEC_URL,
        headers=headers,
        data=json.dumps(data),
        verify=False   # ✅ ADD THIS
        )
        print(response.text)

if __name__ == "__main__":
    send_logs()