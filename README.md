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


## Live Previews & Screenshots
### Grafana Real-Time Telemetry Dashboard
<img width="1917" height="901" alt="Grafana Real-Time Telemetry Dashboard" src="https://github.com/user-attachments/assets/6f2bcf68-604e-40a5-8dfa-8683e2782c1a" />

### Distributed Tracing OpenTelemetry Jaeger
<img width="1907" height="907" alt="Distributed Tracing (OpenTelemetry + Jaeger)" src="https://github.com/user-attachments/assets/70bf137b-d40b-4d75-a7e5-665b33856a75" />

### Gemini AI Root Cause Analysis
<img width="1637" height="541" alt="Automated Gemini AI Root Cause Analysis" src="https://github.com/user-attachments/assets/5bf9bc8c-a24c-498a-895a-b1bb5f7bcc7c" />

### Architecture Live Previews
<img width="1621" height="430" alt="Architecture   Live Previews" src="https://github.com/user-attachments/assets/9789e9f4-d785-4071-a812-e51ac2434434" />
