import time
from datetime import datetime
from elasticsearch import Elasticsearch

es = Elasticsearch(['http://localhost:9200'])

# A specific IP to make it look like a real threat in your dashboard
ATTACKER_IP = "185.220.101.10" 

print(f"SIMULATING ATTACK: Sending 30 failed logins from {ATTACKER_IP}...")

for i in range(500):
    attack_doc = {
        "timestamp": datetime.utcnow().isoformat(),
        "user_name": "admin",
        "source_ip": ATTACKER_IP,
        "action": "LOGIN_FAILURE",
        "severity": "CRITICAL",
        "message": "Multiple failed attempts - Brute Force Detected"
    }
    es.index(index="cloud-security-logs", body=attack_doc)
    print(f"Attack attempt {i+1} sent.")
    time.sleep(0.1) # Fast bursts

print("Simulation complete. Refresh your Kibana Dashboard!")
