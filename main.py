from prometheus_client import Gauge, generate_latest
from fastapi import Response, FastAPI, Depends
from typing import List
from remediation import trigger_self_healing
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
import models, schemas
from database import engine, SessionLocal
from analyzer import check_for_anomaly
from ai_agent import generate_root_cause_analysis  # NEW: Import the AI Brain
from auth import create_access_token, verify_token

# --- OPENTELEMETRY IMPORTS ---
from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import OTLPSpanExporter
from opentelemetry import trace
from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor, ConsoleSpanExporter
from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor

# --- OPENTELEMETRY TRACER CONFIGURATION ---
resource = Resource.create({"service.name": "observability-api"})
provider = TracerProvider(resource=resource)
trace.set_tracer_provider(provider)
otlp_exporter = OTLPSpanExporter(endpoint="http://host.docker.internal:4317", insecure=True)
provider.add_span_processor(BatchSpanProcessor(otlp_exporter))
tracer = trace.get_tracer(__name__)
# ------------------------------------------

# --- PROMETHEUS METRICS GAUGES ---
cpu_gauge = Gauge('server_cpu_usage', 'CPU usage of the server', ['server_id'])
ram_gauge = Gauge('server_memory_usage', 'Memory usage of the server', ['server_id'])
disk_gauge = Gauge('server_disk_io', 'Disk IO of the server', ['server_id'])
network_gauge = Gauge('server_network_throughput', 'Network throughput', ['server_id'])
db_latency_gauge = Gauge('server_db_latency', 'Database latency', ['server_id'])
# ---------------------------------

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Cloud Observability API")

# --- AUTO-INSTRUMENT FASTAPI ---
FastAPIInstrumentor.instrument_app(app)
# -------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"], 
    allow_headers=["*"], 
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/health")
def health_check():
    return {"status": "healthy", "message": "The Observability API is online."}

@app.post("/login")
def login():
    token = create_access_token({"sub": "admin_user"})
    return {"access_token": token, "token_type": "bearer"}

@app.post("/metrics/", response_model=schemas.MetricResponse)
def create_metric(metric: schemas.MetricCreate, db: Session = Depends(get_db), token: dict = Depends(verify_token)):
    db_metric = models.SystemMetric(**metric.model_dump())
    db.add(db_metric)
    db.commit()
    db.refresh(db_metric)

    # --- NEW: Update Prometheus Gauges ---
    cpu_gauge.labels(server_id=metric.server_id).set(metric.cpu_usage)
    ram_gauge.labels(server_id=metric.server_id).set(metric.memory_usage)
    disk_gauge.labels(server_id=metric.server_id).set(metric.disk_io)
    network_gauge.labels(server_id=metric.server_id).set(metric.network_throughput)
    db_latency_gauge.labels(server_id=metric.server_id).set(metric.db_latency)
    # -------------------------------------

    # --- Automated Remediation Check ---
    remediation_action = None
    if db_metric.status == "CRITICAL":
        remediation_action = trigger_self_healing(
            server_id=db_metric.server_id,
            metric_data={"cpu_usage": db_metric.cpu_usage, "memory_usage": db_metric.memory_usage}
        )
    # ----------------------------------------

    past_records = db.query(models.SystemMetric).filter(
        models.SystemMetric.server_id == metric.server_id
    ).order_by(models.SystemMetric.id.desc()).limit(20).all()
    
    past_cpu = [r.cpu_usage for r in past_records]

    if db_metric.status == "CRITICAL" or check_for_anomaly(metric.cpu_usage, past_cpu):
        error_msg = f"ANOMALY DETECTED: CPU usage at {metric.cpu_usage}% is statistically abnormal."
        
        # --- CUSTOM OPENTELEMETRY SPAN FOR AI CALL ---
        with tracer.start_as_current_span("ai_anomaly_detection") as span:
            span.set_attribute("server_id", metric.server_id)
            span.set_attribute("cpu_usage", metric.cpu_usage)
            
            ai_report = generate_root_cause_analysis(
                server_id=metric.server_id,
                cpu_usage=metric.cpu_usage,
                memory_usage=metric.memory_usage,
                disk_io=metric.disk_io,
                network_throughput=metric.network_throughput,
                db_latency=metric.db_latency,
                error_message=error_msg
            )
            # ---------------------------------------------

        # Save the log AND the AI report to the database
        alert = models.SystemLog(
            server_id=metric.server_id,
            log_level="ERROR",
            message=error_msg,
            rca_report=ai_report
        )
        db.add(alert)
        db.commit()

    return db_metric

@app.get("/metrics/", response_model=List[schemas.MetricResponse])
def read_metrics(skip: int = 0, limit: int = 50, db: Session = Depends(get_db)):
    return db.query(models.SystemMetric).offset(skip).limit(limit).all()

@app.get("/logs/", response_model=List[schemas.LogResponse])
def read_logs(skip: int = 0, limit: int = 50, db: Session = Depends(get_db)):
    return db.query(models.SystemLog).order_by(models.SystemLog.id.desc()).offset(skip).limit(limit).all()

# --- NEW: Prometheus Scrape Endpoint ---
@app.get("/prometheus-metrics")
def get_prometheus_metrics():
    return Response(generate_latest(), media_type="text/plain")
# ---------------------------------------