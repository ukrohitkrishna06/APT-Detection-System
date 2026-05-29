import json
import requests
import urllib3
from datetime import datetime
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def simulate_splunk(event_data):
    url = "https://localhost:8088/services/collector"   # Splunk HEC

    headers = {
        "Authorization": "Splunk 24d46dd7-aeea-4f4b-9d97-f1c6b71a714b"
    }

    payload = {
        "time": datetime.now().timestamp(),
        "sourcetype": "apt_detection",
        "index": "main",
        "event": event_data
    }

    response = requests.post(
    url,
    headers=headers,
    data=json.dumps(payload),
    verify=False   #ADD THIS LINE
    )   

    print("\n===== 🚨 SENT TO SPLUNK =====")
    print("Response:", response.text)