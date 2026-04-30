# DataPulse AI

An enterprise-grade, full-stack SaaS platform for AI-powered data engineering, ETL, analytics, anomaly detection, and intelligent reporting.

## 🚀 Features

- **Real-time ETL Pipelines**: Build, schedule, and monitor data pipelines
- **AI-Powered Insights**: Natural language queries, root cause analysis, automated recommendations
- **Data Quality Monitoring**: Anomaly detection, validation scoring, drift detection
- **Advanced Analytics**: Forecasting, trend analysis, KPI dashboards
- **Multi-tenant Architecture**: Full RBAC with Admin/Analyst/Viewer roles
- **Production-Grade**: Enterprise architecture, async operations, comprehensive logging

## 📋 Tech Stack

### Backend
- FastAPI + Uvicorn
- PostgreSQL + SQLAlchemy (async)
- Redis + Celery
- OpenAI API integration
- Prometheus monitoring
- Loguru logging

### Frontend
- React 18 + TypeScript
- Vite
- Tailwind CSS + ShadCN/UI
- Zustand + React Query
- Framer Motion animations

### Infrastructure
- Docker + Docker Compose
- Nginx reverse proxy
- AWS S3 integration
- GitHub Actions CI/CD

## 📁 Project Structure

```
DataPulse/
├── backend/
│   ├── app/
│   │   ├── api/              # API route handlers
│   │   ├── auth/             # Authentication system
│   │   ├── core/             # Configuration, logging
│   │   ├── models/           # SQLAlchemy models
│   │   ├── schemas/          # Pydantic schemas
│   │   ├── repositories/     # Data access layer
│   │   ├── services/         # Business logic
│   │   ├── ai/               # AI integration
│   │   ├── etl/              # ETL pipeline engine
│   │   ├── analytics/        # Analytics engine
│   │   ├── monitoring/       # Monitoring & metrics
│   │   ├── decorators/       # Custom decorators
│   │   ├── tasks/            # Celery tasks
│   │   ├── utils/            # Utilities
│   │   └── tests/            # Tests
│   ├── pyproject.toml
│   └── main.py
├── frontend/
│   ├── src/
│   │   ├── components/       # React components
│   │   ├── pages/            # Page components
│   │   ├── layouts/          # Layout components
│   │   ├── hooks/            # Custom hooks
│   │   ├── services/         # API services
│   │   ├── store/            # State management
│   │   ├── utils/            # Utilities
│   │   ├── routes/           # Route definitions
│   │   └── styles/           # Global styles
│   ├── package.json
│   └── vite.config.ts
├── docker/
│   ├── Dockerfile.backend
│   ├── Dockerfile.frontend
│   └── nginx.conf
├── docker-compose.yml
├── config/
│   └── (environment configs)
├── scripts/
│   └── (setup & utility scripts)
├── .env.example
├── README.md
└── CONTRIBUTING.md
```

## 🚀 Quick Start

### Prerequisites
- Docker & Docker Compose
- Python 3.11+
- Node.js 18+
- AWS S3 credentials (optional for local dev)

### Local Development

1. **Clone & Setup**
   ```bash
   git clone <repo>
   cd DataPulse
   cp .env.example .env
   ```

2. **Backend Setup**
   ```bash
   cd backend
   poetry install
   poetry run alembic upgrade head
   poetry run python -m app.main
   ```

3. **Frontend Setup**
   ```bash
   cd frontend
   pnpm install
   pnpm dev
   ```

4. **Docker Compose (Recommended)**
   ```bash
   docker-compose up -d
   ```

## 📚 API Documentation

Once running, visit `http://localhost:8000/docs` for interactive Swagger documentation.

## 🧪 Testing

```bash
cd backend
poetry run pytest                    # Run all tests
poetry run pytest -v --cov         # With coverage
```

## 🔐 Authentication

The platform uses JWT with refresh token rotation:
- Access tokens: 15 minutes
- Refresh tokens: 7 days
- Roles: Admin, Analyst, Viewer

## 📊 Database Migrations

```bash
cd backend
poetry run alembic migration --autogenerate -m "Description"
poetry run alembic upgrade head
```

## 🐳 Docker Deployment

```bash
docker-compose -f docker-compose.yml up -d
```

View logs:
```bash
docker-compose logs -f backend
docker-compose logs -f frontend
```

## 📖 Documentation

- [Deployment Guide](./docs/DEPLOYMENT.md)
- [API Reference](./docs/API.md)
- [Architecture](./docs/ARCHITECTURE.md)
- [Contributing](./CONTRIBUTING.md)

## 🎯 Development Phases

- **Phase 1**: Backend foundation, auth, database ✅
- **Phase 2**: ETL engine, AI integration, analytics
- **Phase 3**: Frontend UI, dashboards, visualizations
- **Phase 4**: Testing, Docker, deployment

## 📝 License

MIT License - see LICENSE file

## 👥 Author

DataPulse Development Team
