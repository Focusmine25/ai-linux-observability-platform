# AI-Powered Linux System Monitoring & Observability Platform

## Overview
This project is a full observability stack built using Python, Prometheus, Grafana, and Docker.  
It collects real-time system metrics and visualizes them through dashboards.

---

## Architecture

Python Exporter → Prometheus → Grafana Dashboard

---

## Features

- Real-time CPU monitoring
- Memory usage tracking
- Disk utilization metrics
- System health scoring model
- Live Grafana dashboards
- Dockerized monitoring stack

---

## Tech Stack

- Python (psutil, HTTP server)
- Prometheus
- Grafana
- Docker
- WSL (Linux environment on Windows)

---

## How to Run

### 1. Start monitoring stack
```bash
docker compose up -d