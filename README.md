# Intelligent Cloud Monitoring API

A containerized, full-stack cloud observability platform that simulates server telemetry, visualizes live metrics, traces distributed requests, and uses Google Gemini AI for automated Root Cause Analysis (RCA) and self-healing diagnostics.

## Key Features
* **Telemetry Ingestion:** FastAPI backend processing CPU, RAM, Disk I/O, Network Throughput, and Database Latency metrics.
* **Real-Time Dashboards:** Prometheus time-series aggregation paired with a persistent Grafana dashboard.
* **AI Root Cause Analysis:** Automatically sends critical system states and statistical CPU anomalies to Google Gemini AI to generate RCA reports saved in SQLite.
* **Distributed Tracing:** Instrumented with OpenTelemetry to route request traces to Jaeger.
* **Automated Remediation:** Triggers simulated self-healing routines when critical thresholds are breached.
* **JWT Authentication:** Secures API endpoints using Bearer token authentication.

## Tech Stack
* **Backend:** Python, FastAPI, SQLAlchemy, SQLite
* **Observability:** Prometheus, Grafana, OpenTelemetry, Jaeger
* **AI:** Google Gemini API
* **Infrastructure:** Docker, Docker Compose

## Quick Start

### 1. Prerequisites
* Docker Desktop installed and running
* Python 3.10+
* A Google Gemini API key

### 2. Configure Environment
Create a `.env` file in the root folder and add your Gemini API key:
```env
GEMINI_API_KEY=your_api_key_here
```

### 3. Start the Containers
Build and run the 4-container stack (`cloud-api`, `prometheus`, `grafana`, `jaeger`):
```bash
docker-compose up -d --build
```

### 4. Run the Metric Simulator
In a separate terminal, start generating live server metrics:
```bash
python simulator.py
```

## Service Endpoints
* **Grafana Dashboard:** `http://localhost:3000`
* **Prometheus:** `http://localhost:9090`
* **Jaeger Tracing:** `http://localhost:16686`
* **FastAPI Swagger Docs:** `http://localhost:8000/docs`