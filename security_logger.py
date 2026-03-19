import time
import random
import uuid
from datetime import datetime
from elasticsearch import Elasticsearch

# --- ACTUAL CONFIGURATION FOR ES 7.17 ---
# Since you saw the JSON response earlier, we use localhost:9200 with no password
es = Elasticsearch(['http://localhost:9200'])

def generate_security_event():
    users = ["admin_azure@company.com", "dev_ops_user", "system_root", "guest_temp"]
    ips = ["13.77.10.5", "20.42.5.11","194.168.1.2", "172.16.0.10"]
    actions = ["LOGIN_SUCCESS", "LOGIN_FAILURE", "FILE_ACCESS", "VM_START", "VM_STOP"]
    
    event_type = random.choice(actions)
    
    # Standard format for ES 7.x
    return {
        "timestamp": datetime.utcnow().isoformat(),
        "event_id": str(uuid.uuid4()),
        "user_name": random.choice(users),
        "source_ip": random.choice(ips),
        "action": event_type,
        "severity": "HIGH" if event_type == "LOGIN_FAILURE" else "LOW",
        "message": f"Cloud event {event_type} recorded on security-monitor-rg"
    }

print("Pushing logs to Elasticsearch 7.17... (Ctrl+C to stop)")

if not es.ping():
    print("Connection failed! Is Elasticsearch running?")
else:
    while True:
        try:
            log_data = generate_security_event()
            # Indexing into 'cloud-security-logs'
            es.index(index="cloud-security-logs", body=log_data)
            print(f"Logged: {log_data['action']} from {log_data['source_ip']}")
            time.sleep(2)
        except Exception as e:
            print(f"Error: {e}")
            break
