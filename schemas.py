from pydantic import BaseModel
from datetime import datetime

# The data we expect to receive from the simulation
class MetricCreate(BaseModel):
    server_id: str
    cpu_usage: float
    memory_usage: float
    status: str
    disk_io: float
    network_throughput: float
    db_latency: float

# The data we send back to the user (includes auto-generated ID and timestamp)
class MetricResponse(MetricCreate):
    id: int
    timestamp: datetime

    class Config:
        from_attributes = True

# The data we send back to the user for logs
class LogResponse(BaseModel):
    id: int
    timestamp: datetime
    server_id: str
    log_level: str
    message: str
    rca_report: str | None = None  # NEW: Allow the report to be sent back

    class Config:
        from_attributes = True