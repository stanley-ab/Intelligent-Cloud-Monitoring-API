import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load the secure API key from the .env file
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

# Configure the AI
genai.configure(api_key=api_key)
model = genai.GenerativeModel('gemini-2.5-flash')

def generate_root_cause_analysis(server_id: str, cpu_usage: float, memory_usage: float, disk_io: float, network_throughput: float, db_latency: float, error_message: str) -> str:
    prompt = f"""
    You are a Senior Site Reliability Engineer analyzing a server failure.
    
    Server ID: {server_id}
    Current CPU Usage: {cpu_usage}%
    Current Memory Usage: {memory_usage}%
    Disk I/O Activity: {disk_io}%
    Network Throughput: {network_throughput} MB/s
    Database Latency: {db_latency} ms
    System Log Error: {error_message}
    
    Write a brief, professional Root Cause Analysis (RCA) report based on these metrics. 
    Include:
    1. A potential root cause correlating these specific metrics (e.g., if DB latency and CPU are both high, explain why).
    2. Two immediate actionable steps to resolve the issue and stabilize the server.
    Keep it under 150 words and format it clearly.
    """
    
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Failed to generate AI report: {str(e)}"