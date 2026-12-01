from sqlalchemy import Column, Integer, String, Float, DateTime
from database import Base
import datetime

class SystemMetric(Base):
    __tablename__ = "system_metrics"

    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)
    server_id = Column(String, index=True)
    cpu_usage = Column(Float)
    memory_usage = Column(Float)
    
    # --- NEW: Expanded Telemetry Fields ---
    disk_io = Column(Float, default=0.0)             # Hard drive activity
    network_throughput = Column(Float, default=0.0)  # Network traffic in MB/s
    db_latency = Column(Float, default=0.0)          # Database response time in ms
    # --------------------------------------
    
    status = Column(String) # e.g., "OK", "WARNING", "CRITICAL"

class SystemLog(Base):
    __tablename__ = "system_logs"

    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)
    server_id = Column(String, index=True)
    log_level = Column(String) # e.g., "INFO", "ERROR"
    message = Column(String)
    rca_report = Column(String, nullable=True) # NEW: Stores the AI's analysis