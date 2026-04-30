# DataPulse AI - Deployment & Setup Guide

## 📋 Table of Contents

1. [Local Development Setup](#local-development-setup)
2. [Docker Deployment](#docker-deployment)
3. [Database Setup](#database-setup)
4. [Environment Configuration](#environment-configuration)
5. [Running the Application](#running-the-application)
6. [API Documentation](#api-documentation)
7. [Testing](#testing)
8. [Production Deployment](#production-deployment)

---

## Local Development Setup

### Prerequisites

- Python 3.11+
- Node.js 18+
- PostgreSQL 15+
- Redis 7+
- Docker & Docker Compose (recommended)

### Backend Setup

#### 1. Install Python Dependencies

```bash
cd backend

# Create virtual environment (or let Poetry handle it)
poetry install
```

#### 2. Configure Environment

```bash
# Copy environment template
cp ../.env.example ../.env

# Update .env with your configuration
nano ../.env  # or open in your editor
```

#### 3. Initialize Database

```bash
# Run Alembic migrations
poetry run alembic upgrade head
```

#### 4. Start Backend Server

```bash
# Development with auto-reload
poetry run uvicorn main:app --reload --host 0.0.0.0 --port 8000

# Production
poetry run uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
```

Backend will be available at `http://localhost:8000`

API Documentation: `http://localhost:8000/api/docs`

### Frontend Setup

#### 1. Install Node Dependencies

```bash
cd frontend

# Using pnpm (recommended)
pnpm install

# Or using npm
npm install

# Or using yarn
yarn install
```

#### 2. Start Development Server

```bash
# Using pnpm
pnpm dev

# Or using npm
npm run dev

# Or using yarn
yarn dev
```

Frontend will be available at `http://localhost:5173`

---

## Docker Deployment

### Using Docker Compose (Recommended for Development/Staging)

#### 1. Setup Environment File

```bash
cp .env.example .env
```

#### 2. Start All Services

```bash
# Start all containers
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

**Services Started:**
- PostgreSQL (port 5432)
- Redis (port 6379)
- Backend API (port 8000)
- Frontend (port 3000/80)
- Celery Worker
- Prometheus (optional)

#### 3. Access Applications

- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/api/docs
- Prometheus: http://localhost:9090 (if enabled)

#### 4. Verify Services

```bash
# Check health
curl http://localhost:8000/health

# Check readiness
curl http://localhost:8000/ready
```

---

## Database Setup

### PostgreSQL Connection

The application uses PostgreSQL with async SQLAlchemy.

#### Connection String Format

```
postgresql+asyncpg://user:password@localhost:5432/datapulse_db
```

#### Default Credentials (Development)

```
Username: datapulse
Password: datapulse_pass
Database: datapulse_db
```

### Alembic Migrations

#### Create New Migration

```bash
cd backend

# Auto-generate based on model changes
poetry run alembic revision --autogenerate -m "Description of changes"

# Or create empty migration
poetry run alembic revision -m "Description"
```

#### Apply Migrations

```bash
# Upgrade to latest
poetry run alembic upgrade head

# Upgrade to specific revision
poetry run alembic upgrade <revision>

# Downgrade one version
poetry run alembic downgrade -1
```

#### View Migration History

```bash
poetry run alembic history
```

---

## Environment Configuration

### Required Environment Variables

```env
# Environment
ENV=development                    # development, testing, production
DEBUG=True

# Database
DATABASE_URL=postgresql+asyncpg://user:pass@localhost:5432/db
DATABASE_ECHO=False

# Redis
REDIS_URL=redis://localhost:6379/0

# JWT
SECRET_KEY=your-secret-key-min-32-chars
JWT_ALGORITHM=HS256
JWT_ACCESS_TOKEN_EXPIRY=900
JWT_REFRESH_TOKEN_EXPIRY=604800

# CORS
ALLOWED_ORIGINS=http://localhost:3000,http://localhost:5173
CORS_CREDENTIALS=True

# AWS S3
AWS_ACCESS_KEY_ID=your_key
AWS_SECRET_ACCESS_KEY=your_secret
AWS_REGION=us-east-1
S3_BUCKET_NAME=datapulse-dev

# OpenAI
OPENAI_API_KEY=sk-...
OPENAI_MODEL=gpt-4o-mini

# Email (Optional)
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your-email@gmail.com
SMTP_PASSWORD=your-app-password
```

---

## Running the Application

### Quick Start (Docker)

```bash
# 1. Build images
docker-compose build

# 2. Start services
docker-compose up -d

# 3. Run migrations
docker-compose exec backend poetry run alembic upgrade head

# 4. Access
# Frontend: http://localhost:3000
# Backend: http://localhost:8000/api/docs
```

### Full Stack Locally

```bash
# Terminal 1: PostgreSQL
docker run --name postgres -e POSTGRES_PASSWORD=pass -p 5432:5432 -d postgres:15

# Terminal 2: Redis
docker run --name redis -p 6379:6379 -d redis:7

# Terminal 3: Backend
cd backend
poetry install
poetry run alembic upgrade head
poetry run uvicorn main:app --reload

# Terminal 4: Frontend
cd frontend
pnpm install
pnpm dev

# Terminal 5: Celery (optional)
cd backend
poetry run celery -A app.tasks worker --loglevel=info
```

---

## API Documentation

### Interactive API Docs

- **Swagger UI**: http://localhost:8000/api/docs
- **ReDoc**: http://localhost:8000/api/redoc

### Key Endpoints

#### Authentication

```
POST   /api/auth/register           # Register new user
POST   /api/auth/login              # Login (get tokens)
POST   /api/auth/refresh            # Refresh access token
POST   /api/auth/logout             # Logout
GET    /api/auth/me                 # Get current user
GET    /api/auth/profile            # Get user profile
PUT    /api/auth/profile            # Update profile
PUT    /api/auth/password           # Change password
```

#### User Management (Admin only)

```
GET    /api/users                   # List all users
GET    /api/users/{id}              # Get user details
PUT    /api/users/{id}/role         # Update user role
PUT    /api/users/{id}/status       # Update user status
DELETE /api/users/{id}              # Delete user
GET    /api/audit-logs/all          # Get audit logs
```

#### Health

```
GET    /api/health                  # Health check
GET    /api/ready                   # Readiness check
```

---

## Testing

### Backend Tests

```bash
cd backend

# Run all tests
poetry run pytest

# Run with coverage
poetry run pytest --cov=app --cov-report=html

# Run specific test file
poetry run pytest app/tests/test_auth.py

# Run with verbose output
poetry run pytest -v

# Run in watch mode (requires pytest-watch)
poetry run ptw
```

### Frontend Tests

```bash
cd frontend

# Run all tests
pnpm test

# Run in watch mode
pnpm test --watch

# Generate coverage
pnpm test --coverage
```

---

## Production Deployment

### AWS EC2 Deployment

#### 1. Server Setup

```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install dependencies
sudo apt install -y python3.11 python3.11-dev python3-pip postgresql-client redis-tools

# Install Docker
curl -fsSL https://get.docker.com -o get-docker.sh && sudo sh get-docker.sh

# Add user to docker group
sudo usermod -aG docker $USER
```

#### 2. Deploy Application

```bash
# Clone repository
git clone <your-repo> datapulse
cd datapulse

# Setup environment
cp .env.example .env
# Edit .env with production values
nano .env

# Start services
docker-compose -f docker-compose.yml up -d

# View logs
docker-compose logs -f
```

#### 3. SSL/HTTPS Setup (with Let's Encrypt)

```bash
# Install Certbot
sudo apt install -y certbot python3-certbot-nginx

# Generate certificate
sudo certbot certonly --standalone -d yourdomain.com

# Update Nginx configuration (in docker/nginx.conf)
# Add SSL configuration and redirect HTTP to HTTPS
```

#### 4. RDS Database (AWS)

Create an RDS PostgreSQL instance and update:

```env
DATABASE_URL=postgresql+asyncpg://user:pass@your-rds-endpoint:5432/datapulse_db
```

#### 5. ElastiCache (AWS Redis)

Create ElastiCache Redis cluster and update:

```env
REDIS_URL=redis://your-elasticache-endpoint:6379/0
```

### Cloud Deployment Alternatives

#### Google Cloud Run

```bash
# Build and deploy
gcloud run deploy datapulse-api \
  --source . \
  --platform managed \
  --region us-central1 \
  --set-env-vars ENV=production
```

#### DigitalOcean App Platform

1. Connect GitHub repository
2. Configure environment variables
3. Deploy with DigitalOcean's managed database

#### Render.com

Connect git repository and set environment variables through the Render dashboard.

### Monitoring & Maintenance

#### Health Checks

```bash
# Monitor endpoint health
watch -n 5 'curl -s http://localhost:8000/health | jq .'
```

#### Database Backup

```bash
# PostgreSQL backup
pg_dump -h localhost -U datapulse datapulse_db > backup.sql

# Restore
psql -h localhost -U datapulse datapulse_db < backup.sql
```

#### Log Monitoring

```bash
# View Docker logs
docker-compose logs -f backend

# View Nginx logs
docker-compose logs -f frontend
```

#### Performance Monitoring

- Prometheus metrics: http://localhost:9090
- Grafana dashboards (optional): http://localhost:3000

---

## Troubleshooting

### Port Already in Use

```bash
# Find process using port
lsof -i :8000
lsof -i :5173

# Kill process
kill -9 <PID>
```

### Database Connection Issues

```bash
# Test PostgreSQL connection
psql -h localhost -U datapulse -d datapulse_db -c "SELECT 1"

# Test Redis connection
redis-cli ping
```

### Docker Permission Denied

```bash
# Add user to docker group (requires logout/login)
sudo usermod -aG docker $USER
```

### Out of Memory

Increase Docker memory limits in Docker Desktop preferences or docker-compose memory limits.

---

## Performance Optimization

### Database Tuning

- Enable query logging to identify slow queries
- Add indexes on frequently queried columns
- Use connection pooling (configured in settings)
- Implement caching with Redis

### Frontend Optimization

- Code splitting with Vite
- Image optimization
- Lazy loading components
- Gzip compression (Nginx)

### Backend Optimization

- Async database queries
- Caching with Redis
- Background tasks with Celery
- Query optimization and pagination

---

## Support & Resources

- **Documentation**: See README.md
- **API Docs**: http://localhost:8000/api/docs
- **Issues**: GitHub Issues
- **Contributing**: See CONTRIBUTING.md

---

**Last Updated**: 2024-01-01
**Version**: 1.0.0
