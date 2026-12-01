import time
import logging

# Set up a logger so we can see the actions in the terminal
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def trigger_self_healing(server_id: str, metric_data: dict):
    """
    Executes automated repair scripts based on the server's condition.
    """
    logger.warning(f"🚨 CRITICAL ALERT: {server_id} is failing! CPU: {metric_data['cpu_usage']}% | RAM: {metric_data['memory_usage']}%")
    logger.info(f"🔧 INITIATING SELF-HEALING PROTOCOL for {server_id}...")
    
    # Simulate the delay of communicating with a server to restart a service
    time.sleep(1.5) 
    
    # In a real environment, this is where you would use the Docker SDK 
    # or a Kubernetes API call to physically restart the container.
    action_taken = "Restarted primary application service and cleared cache."
    
    logger.info(f"✅ REMEDIATION SUCCESSFUL: {server_id} has been stabilized.")
    
    return action_taken