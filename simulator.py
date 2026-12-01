import time
import random
import requests

# The endpoints
API_URL = "http://127.0.0.1:8000/metrics/"
LOGIN_URL = "http://127.0.0.1:8000/login"  # NEW: Added the login endpoint

# Our fake fleet of servers
SERVERS = ["srv-alpha-01", "srv-beta-02", "srv-gamma-03"]

def generate_metric():
    server_id = random.choice(SERVERS)
    
    # Simulate realistic system loads
    cpu_usage = round(random.uniform(10.0, 99.0), 2)
    memory_usage = round(random.uniform(20.0, 95.0), 2)
    
    # --- NEW: Expanded Telemetry ---
    disk_io = round(random.uniform(5.0, 95.0), 2)             # Hard drive activity
    network_throughput = round(random.uniform(10.0, 500.0), 2) # Network traffic MB/s
    db_latency = round(random.uniform(5.0, 300.0), 2)          # Database wait time in ms
    # -------------------------------
    
    # Updated logic to determine system status based on ALL metrics
    if cpu_usage > 90 or memory_usage > 90 or db_latency > 250 or disk_io > 90:
        status = "CRITICAL"
    elif cpu_usage > 75 or memory_usage > 75 or db_latency > 150:
        status = "WARNING"
    else:
        status = "OK"

    return {
        "server_id": server_id,
        "cpu_usage": cpu_usage,
        "memory_usage": memory_usage,
        "disk_io": disk_io,                       # NEW
        "network_throughput": network_throughput, # NEW
        "db_latency": db_latency,                 # NEW
        "status": status
    }

if __name__ == "__main__":
    print("Starting Cloud Simulation Engine...")
    
    # --- NEW: Authenticate and get the token ---
    try:
        print("Authenticating with API...")
        token_response = requests.post(LOGIN_URL)
        token_response.raise_for_status()  # Check for errors during login
        access_token = token_response.json().get("access_token")
        
        # Package the token into the required Authorization header
        headers = {"Authorization": f"Bearer {access_token}"}
        print("Successfully authenticated! Token acquired.")
    except Exception as e:
        print(f"Failed to authenticate. Exiting. Error: {e}")
        exit(1)
    # -------------------------------------------

    print("Press CTRL+C to stop.")

    while True:
        payload = generate_metric()
        try:
            # --- NEW: Pass the headers with the JWT token in every request ---
            response = requests.post(API_URL, json=payload, headers=headers)
            
            if response.status_code == 200:
                print(f"Sent {payload['server_id']} | CPU: {payload['cpu_usage']}% | Status: {payload['status']} | DB ID: {response.json().get('id')}")
            else:
                print(f"Request Blocked! Status Code: {response.status_code}, Error: {response.text}")
                
        except Exception as e:
            print(f"Failed to connect to API. Is the server running? Error: {e}")
        
        # Wait 2 seconds before sending the next metric
        time.sleep(2)