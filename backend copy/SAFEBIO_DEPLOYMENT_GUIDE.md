# SafeBio Vault APIs - Deployment Guide

## Deployment Architecture

```
┌─────────────────────────────────────────┐
│       Frontend (React/TypeScript)       │
│       - SafeBio Components              │
│       - Consent UI                      │
│       - Health Insights Display         │
└────────────────┬────────────────────────┘
                 │ HTTPS
┌────────────────▼────────────────────────┐
│   FastAPI Backend (main.py)             │
│   - 21 Endpoints (18 + 3 SafeBio)       │
│   - Unified Response Schema             │
│   - Error Handling & Logging            │
└────────────────┬────────────────────────┘
                 │
    ┌────────────┼────────────┐
    │            │            │
    ▼            ▼            ▼
┌────────┐  ┌────────┐  ┌──────────┐
│ Qdrant │  │ Fernet │  │ Logging  │
│ Vector │  │Encrypt │  │ System   │
│   DB   │  │ Keys   │  │          │
└────────┘  └────────┘  └──────────┘
```

## Pre-Deployment Checklist

### Backend Requirements
- [ ] Python 3.8+ installed
- [ ] FastAPI & dependencies installed
- [ ] Qdrant server running or accessible
- [ ] Encryption keys generated and stored
- [ ] All 21 endpoints tested locally
- [ ] Error handling verified
- [ ] Logging configured

### Frontend Requirements
- [ ] Node.js 14+ installed
- [ ] React/TypeScript dependencies installed
- [ ] SafeBio components created
- [ ] API service layer implemented
- [ ] Error handling in place
- [ ] UI/UX reviewed

### Infrastructure Requirements
- [ ] HTTPS certificates configured
- [ ] Environment variables set
- [ ] Database backups configured
- [ ] Monitoring/alerting setup
- [ ] Security policies applied
- [ ] API documentation deployed

## Environment Configuration

### Backend (.env)

```bash
# API Configuration
ENVIRONMENT=production
DEBUG=false
API_PORT=8000
API_HOST=0.0.0.0

# Database
QDRANT_URL=https://qdrant.example.com:6333
QDRANT_API_KEY=your-secure-api-key
QDRANT_TIMEOUT=30

# Encryption
VAULT_KEY=base64-encoded-32-char-fernet-key
ENCRYPTION_ALGORITHM=fernet

# Gemini Integration
GEMINI_API_KEY=your-gemini-api-key

# Logging
LOG_LEVEL=INFO
LOG_FILE=/var/log/mindset-x/backend.log

# Monitoring
SENTRY_DSN=https://your-sentry-dsn@sentry.io/project
DATADOG_API_KEY=your-datadog-key

# CORS
ALLOWED_ORIGINS=https://mindset-x.example.com,https://api.mindset-x.example.com

# Security
SECURE_COOKIES=true
SAME_SITE_COOKIES=Lax
```

### Frontend (.env)

```bash
# API Configuration
REACT_APP_API_URL=https://api.mindset-x.example.com
REACT_APP_API_TIMEOUT=30000

# Analytics
REACT_APP_GOOGLE_ANALYTICS_ID=UA-XXXXXXXXX-X
REACT_APP_SENTRY_DSN=https://your-sentry-dsn@sentry.io/project

# Feature Flags
REACT_APP_ENABLE_SAFEBIO=true
REACT_APP_ENABLE_ANALYTICS=true

# App Configuration
REACT_APP_VERSION=1.0.0
REACT_APP_ENVIRONMENT=production
```

## Deployment Steps

### 1. Prepare Backend

```bash
# Clone repository
git clone https://github.com/mindset-x/backend.git
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Generate encryption key
python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"
# Save output to VAULT_KEY in .env

# Test locally
python main.py
# Visit http://localhost:8000/health to verify
```

### 2. Configure Production Environment

```bash
# Create production .env
cp .env.example .env
nano .env  # Edit with production values

# Verify configuration
python scripts/verify_config.py

# Run database migrations (if any)
python scripts/migrate_database.py

# Test all endpoints
python scripts/test_endpoints.py
```

### 3. Set Up Qdrant

**Option A: Cloud Qdrant**

```bash
# Create account at https://cloud.qdrant.io
# Create new cluster
# Get API URL and key
# Add to .env:
QDRANT_URL=https://your-cluster-id.qdrant.io
QDRANT_API_KEY=your-secure-api-key

# Verify connection
curl -H "api-key: $QDRANT_API_KEY" $QDRANT_URL/health
```

**Option B: Self-Hosted Qdrant**

```bash
# Docker Compose (docker-compose.yml)
version: '3.8'
services:
  qdrant:
    image: qdrant/qdrant:latest
    ports:
      - "6333:6333"
    volumes:
      - ./qdrant_storage:/qdrant/storage
    environment:
      - QDRANT_API_KEY=your-secure-api-key
    networks:
      - backend

networks:
  backend:
    driver: bridge

# Start
docker-compose up -d
docker-compose logs -f qdrant

# Verify
curl http://localhost:6333/health
```

### 4. Deploy Backend

**Option A: Docker**

Create `Dockerfile`:

```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY . .

# Expose port
EXPOSE 8000

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=40s --retries=3 \
  CMD python -c "import requests; requests.get('http://localhost:8000/health')"

# Run
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

Create `docker-compose.yml`:

```yaml
version: '3.8'

services:
  backend:
    build: .
    ports:
      - "8000:8000"
    environment:
      - ENVIRONMENT=production
      - VAULT_KEY=${VAULT_KEY}
      - QDRANT_URL=${QDRANT_URL}
      - QDRANT_API_KEY=${QDRANT_API_KEY}
    volumes:
      - ./logs:/app/logs
    depends_on:
      - qdrant
    networks:
      - backend
    restart: unless-stopped

  qdrant:
    image: qdrant/qdrant:latest
    ports:
      - "6333:6333"
    volumes:
      - ./qdrant_storage:/qdrant/storage
    networks:
      - backend
    restart: unless-stopped

networks:
  backend:
    driver: bridge
```

Deploy:

```bash
# Build and start
docker-compose up -d

# Verify
docker-compose logs -f backend
curl http://localhost:8000/health

# Check endpoints
curl http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "test"}'
```

**Option B: Kubernetes**

Create `k8s/backend-deployment.yaml`:

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: mindset-x-backend
  labels:
    app: mindset-x
    component: backend
spec:
  replicas: 3
  selector:
    matchLabels:
      app: mindset-x
      component: backend
  template:
    metadata:
      labels:
        app: mindset-x
        component: backend
    spec:
      containers:
      - name: backend
        image: mindset-x/backend:1.0.0
        ports:
        - containerPort: 8000
        env:
        - name: ENVIRONMENT
          value: "production"
        - name: VAULT_KEY
          valueFrom:
            secretKeyRef:
              name: safebio-secrets
              key: vault-key
        - name: QDRANT_URL
          valueFrom:
            configMapKeyRef:
              name: safebio-config
              key: qdrant-url
        - name: QDRANT_API_KEY
          valueFrom:
            secretKeyRef:
              name: safebio-secrets
              key: qdrant-api-key
        livenessProbe:
          httpGet:
            path: /health
            port: 8000
          initialDelaySeconds: 30
          periodSeconds: 10
        readinessProbe:
          httpGet:
            path: /health
            port: 8000
          initialDelaySeconds: 20
          periodSeconds: 5
        resources:
          requests:
            cpu: "500m"
            memory: "512Mi"
          limits:
            cpu: "1000m"
            memory: "1024Mi"
---
apiVersion: v1
kind: Service
metadata:
  name: mindset-x-backend-service
spec:
  selector:
    app: mindset-x
    component: backend
  type: LoadBalancer
  ports:
  - protocol: TCP
    port: 80
    targetPort: 8000
```

Deploy to Kubernetes:

```bash
# Create secrets
kubectl create secret generic safebio-secrets \
  --from-literal=vault-key=$(echo -n "$VAULT_KEY" | base64) \
  --from-literal=qdrant-api-key=$(echo -n "$QDRANT_API_KEY" | base64)

# Create configmap
kubectl create configmap safebio-config \
  --from-literal=qdrant-url=$QDRANT_URL

# Deploy
kubectl apply -f k8s/backend-deployment.yaml

# Verify
kubectl get pods
kubectl logs -f deployment/mindset-x-backend
```

### 5. Deploy Frontend

```bash
# Navigate to frontend
cd ../frontend

# Install dependencies
npm install

# Build production bundle
npm run build

# Output: build/ directory ready for deployment
```

**Option A: Static Hosting (AWS S3 + CloudFront)**

```bash
# Build
npm run build

# Deploy to S3
aws s3 sync build/ s3://mindset-x-static-site/ \
  --delete \
  --cache-control "public, max-age=3600"

# Invalidate CloudFront
aws cloudfront create-invalidation \
  --distribution-id E1234ABCD \
  --paths "/*"
```

**Option B: Docker (Frontend Server)**

Create `Dockerfile.frontend`:

```dockerfile
FROM node:18 AS builder
WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .
RUN npm run build

FROM nginx:alpine
COPY --from=builder /app/build /usr/share/nginx/html
COPY nginx.conf /etc/nginx/nginx.conf
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
```

Deploy:

```bash
docker build -f Dockerfile.frontend -t mindset-x/frontend:1.0.0 .
docker tag mindset-x/frontend:1.0.0 your-registry/mindset-x/frontend:1.0.0
docker push your-registry/mindset-x/frontend:1.0.0
```

### 6. Configure SSL/TLS

**Using Let's Encrypt with Nginx**

```nginx
# /etc/nginx/sites-available/mindset-x.com
server {
    listen 80;
    server_name mindset-x.com api.mindset-x.com;
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name mindset-x.com api.mindset-x.com;

    # SSL certificates
    ssl_certificate /etc/letsencrypt/live/mindset-x.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/mindset-x.com/privkey.pem;
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_ciphers HIGH:!aNULL:!MD5;

    # Security headers
    add_header Strict-Transport-Security "max-age=31536000; includeSubDomains" always;
    add_header X-Frame-Options "SAMEORIGIN" always;
    add_header X-Content-Type-Options "nosniff" always;
    add_header X-XSS-Protection "1; mode=block" always;

    # Backend proxy
    location /api/ {
        proxy_pass http://backend:8000/;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    # Frontend
    location / {
        proxy_pass http://frontend:80;
    }
}
```

Enable SSL:

```bash
# Install Certbot
sudo apt-get install certbot python3-certbot-nginx

# Get certificate
sudo certbot certonly --nginx -d mindset-x.com -d api.mindset-x.com

# Enable auto-renewal
sudo systemctl enable certbot.timer
sudo systemctl start certbot.timer
```

### 7. Set Up Monitoring & Logging

**Sentry Configuration**

```python
# In main.py
import sentry_sdk
from sentry_sdk.integrations.fastapi import FastApiIntegration

sentry_sdk.init(
    dsn=os.getenv("SENTRY_DSN"),
    integrations=[FastApiIntegration()],
    traces_sample_rate=1.0,
    environment=os.getenv("ENVIRONMENT")
)
```

**Logging Configuration**

```python
import logging
from pythonjsonlogger import jsonlogger

# JSON logging for production
logger = logging.getLogger()
handler = logging.FileHandler(os.getenv("LOG_FILE", "/var/log/mindset-x/backend.log"))
formatter = jsonlogger.JsonFormatter()
handler.setFormatter(formatter)
logger.addHandler(handler)
logger.setLevel(os.getenv("LOG_LEVEL", "INFO"))
```

### 8. Database Backup & Recovery

**Automated Backup (Cron Job)**

```bash
# /etc/cron.d/qdrant-backup
0 2 * * * /usr/local/bin/backup-qdrant.sh

# Create backup script: /usr/local/bin/backup-qdrant.sh
#!/bin/bash
BACKUP_DIR="/backups/qdrant"
DATE=$(date +%Y%m%d_%H%M%S)
BACKUP_FILE="$BACKUP_DIR/qdrant_backup_$DATE.tar.gz"

mkdir -p $BACKUP_DIR

# Backup Qdrant storage
tar -czf $BACKUP_FILE /qdrant/storage

# Keep only last 30 days
find $BACKUP_DIR -type f -mtime +30 -delete

# Upload to S3
aws s3 cp $BACKUP_FILE s3://mindset-x-backups/
```

### 9. Performance Optimization

**Caching Configuration**

```python
# In main.py
from fastapi_cache2 import FastAPICache2
from fastapi_cache2.backends.redis import RedisBackend
from redis import asyncio as aioredis

@app.on_event("startup")
async def startup():
    redis = aioredis.from_url("redis://localhost")
    FastAPICache2.init(RedisBackend(redis), prefix="fastapi-cache")
```

**Rate Limiting**

```python
from slowapi import Limiter
from slowapi.util import get_remote_address

limiter = Limiter(key_func=get_remote_address)
app = FastAPI()
app.state.limiter = limiter

@app.post("/bio/upload")
@limiter.limit("100/minute")
async def upload_bio_data(request: Request, req: BioUploadRequest):
    # ...
```

### 10. Health Checks & Readiness

```bash
# Health check endpoint
curl https://api.mindset-x.com/health
# Response: {"status": "healthy"}

# Readiness check
curl https://api.mindset-x.com/ready
# Response: {"ready": true, "services": {"qdrant": true, "database": true}}

# Dependency check
curl https://api.mindset-x.com/dependencies
# Response: {"dependencies": {"qdrant": "connected", "cache": "connected"}}
```

## Post-Deployment Verification

```bash
#!/bin/bash

echo "=== SafeBio Vault Deployment Verification ==="

# 1. Backend Health
echo -n "Backend health: "
curl -s https://api.mindset-x.com/health | jq .status

# 2. Frontend Access
echo -n "Frontend access: "
curl -s -o /dev/null -w "%{http_code}\n" https://mindset-x.com

# 3. Upload Endpoint
echo -n "Upload endpoint: "
curl -X POST https://api.mindset-x.com/bio/upload \
  -H "Content-Type: application/json" \
  -d '{"student_id":"TEST","data_type":"medical_records","metadata":[]}' | jq .status

# 4. SSL Certificate
echo "SSL Certificate:"
curl -s https://api.mindset-x.com --insecure -v 2>&1 | grep "subject="

# 5. Database Connection
echo -n "Database connection: "
curl -s https://api.mindset-x.com/ready | jq '.services.qdrant'

echo "=== Verification Complete ==="
```

## Rollback Plan

```bash
# If deployment fails:

# 1. Stop current containers
docker-compose down

# 2. Restore previous version
git checkout v1.0.0
docker-compose up -d

# 3. Verify health
curl http://localhost:8000/health

# 4. Check logs
docker-compose logs -f backend
```

## Monitoring & Alerts

Configure alerts for:
- ❌ API response time > 1s
- ❌ Error rate > 1%
- ❌ Database connection loss
- ❌ Disk space < 10%
- ❌ Memory usage > 80%

## Production Runbook

### Common Issues & Solutions

| Issue | Cause | Solution |
|-------|-------|----------|
| 503 Service Unavailable | Backend down | Check Docker logs, verify Qdrant connection |
| Slow requests | High load | Scale deployment, check database performance |
| Encryption errors | Bad key | Verify VAULT_KEY in environment |
| CORS errors | Wrong origin | Update ALLOWED_ORIGINS in .env |
| SSL errors | Cert expired | Run certbot renew |

## Support Contacts

- **Infrastructure**: ops@mindset-x.com
- **Backend**: backend-team@mindset-x.com
- **Frontend**: frontend-team@mindset-x.com
- **Security**: security@mindset-x.com

---

**Deployment Status: ✅ Ready for Production**

Last Updated: January 25, 2026
Version: 1.0.0
