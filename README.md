# Todo AI Chatbot - Phase V (Advanced Cloud Deployment)

## Overview
This project implements an AI-powered task management system deployed to DigitalOcean Kubernetes (DOKS) with event-driven features using Kafka and Dapr. The system supports both authenticated and guest users, with strong authentication (2FA) and role-based access controls.

## Architecture
- **Frontend**: React-based ChatKit UI
- **Backend**: FastAPI + Agents SDK + MCP server
- **Database**: Neon Serverless PostgreSQL
- **Messaging**: Kafka for event-driven tasks
- **Service Orchestration**: Dapr sidecars
- **Observability**: kubectl-ai + kagent

## Features
1. Natural language task management
2. Event-driven architecture with Kafka
3. Multi-channel notifications (email, SMS, push)
4. 2FA authentication and RBAC
5. Auto-scaling to handle 10,000+ concurrent users
6. Guest and authenticated user modes

## Getting Started

### Prerequisites
- DigitalOcean account with API token
- `kubectl` installed and configured
- `helm` v3.0+ installed
- `dapr` CLI installed
- Docker installed

### Setup
1. Clone the repository
2. Configure DigitalOcean Kubernetes (DOKS)
3. Set up Neon PostgreSQL database
4. Deploy infrastructure components (Kafka, Dapr)
5. Deploy backend and frontend services

### Deployment
Detailed deployment instructions are in the `quickstart.md` file.

## Project Structure
```
backend/
├── src/
│   ├── models/
│   ├── services/
│   ├── api/
│   └── config/
└── requirements.txt

frontend/
├── src/
│   ├── components/
│   ├── pages/
│   └── services/
└── package.json

helm-charts/
├── todo-chatbot-frontend/
├── todo-chatbot-backend/
├── kafka/
└── dapr/

specs/
└── deployment/
```

## Contributing
Please read `CONTRIBUTING.md` for details on our code of conduct and the process for submitting pull requests.

## License
This project is licensed under the MIT License - see the `LICENSE` file for details.