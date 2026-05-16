import json, os
from datetime import datetime
from config import LOG_FILE

os.makedirs("logs", exist_ok=True)

def log_event(event):
    event["timestamp"] = datetime.utcnow().isoformat()
    with open(LOG_FILE, "a") as f:
        f.write(json.dumps(event) + "\n")
