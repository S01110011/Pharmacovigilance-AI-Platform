# Installation Guide

## Prerequisites

- Python 3.13
- Node.js 22
- Docker and Docker Compose
- PostgreSQL 16 for production
- Redis 7 for production caching
- RabbitMQ or Kafka for production messaging

## Local Development

```bash
docker compose up --build
```

Backend API: `http://localhost:8000/docs`

Frontend dashboard: `http://localhost:3000`

## Kubernetes

```bash
kubectl apply -f infra/k8s/api-deployment.yaml
kubectl apply -f infra/k8s/frontend-deployment.yaml
```

## Helm

```bash
helm upgrade --install pv infra/helm/pharmacovigilance-ai-platform
```

## Production Checklist

- Replace all development secrets.
- Configure managed PostgreSQL with PITR.
- Enable TLS, WAF, and private networking.
- Configure centralized logs, metrics, traces, and alerting.
- Execute validation protocol and document evidence.
- Run penetration test and privacy impact assessment.

