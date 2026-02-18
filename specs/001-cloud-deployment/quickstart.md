# Quickstart Guide: Advanced Cloud Deployment

## Prerequisites

- DigitalOcean account with API token
- `kubectl` installed and configured
- `helm` v3.0+ installed
- `dapr` CLI installed
- Docker installed

## Setup Instructions

### 1. Clone the Repository
```bash
git clone https://github.com/your-org/todo-ai-chatbot.git
cd todo-ai-chatbot
```

### 2. Configure DigitalOcean Kubernetes (DOKS)
```bash
# Install doctl if not already installed
curl -fsSL https://repos.insights.digitalocean.com/install.sh | sudo sh

# Authenticate with DigitalOcean
doctl auth init

# Create a new Kubernetes cluster
doctl kubernetes cluster create advanced-cloud-deployment \
  --region nyc1 \
  --node-pool "name=default;size=s-2vcpu-4gb;count=3"

# Configure kubectl context
doctl kubernetes cluster kubeconfig save advanced-cloud-deployment
```

### 3. Install Dapr
```bash
# Initialize Dapr in the Kubernetes cluster
dapr init -k

# Verify installation
dapr status -k
```

### 4. Set Up Neon PostgreSQL Database
```bash
# Create a new Neon project via the Neon dashboard or CLI
# Get the connection string and save it for later use
# Format: postgresql://username:password@ep-xxxx.us-east-1.aws.neon.tech/dbname?sslmode=require
```

### 5. Deploy Infrastructure Components

#### Deploy Kafka
```bash
# Add the Bitnami Kafka Helm repository
helm repo add bitnami https://charts.bitnami.com/bitnami
helm repo update

# Create namespace for Kafka
kubectl create namespace messaging

# Deploy Kafka using the custom Helm chart
helm install kafka ./helm-charts/kafka \
  --namespace messaging \
  --set auth.clientProtocol=plaintext \
  --set replicaCount=3 \
  --set controller.replicaCount=3
```

#### Deploy Backend Services
```bash
# Create namespace for backend
kubectl create namespace backend

# Create secret for database URL and other sensitive data
kubectl create secret generic todo-backend-secrets \
  --namespace backend \
  --from-literal=DB_URL="your-neon-db-url" \
  --from-literal=JWT_SECRET="your-jwt-secret" \
  --from-literal=KAFKA_BROKER_URL="kafka.messaging.svc.cluster.local:9092"

# Deploy backend using Helm chart
helm install todo-backend ./helm-charts/todo-chatbot-backend \
  --namespace backend \
  --set image.repository="your-docker-repo/todo-backend" \
  --set image.tag="latest" \
  --set replicaCount=3
```

#### Deploy Frontend
```bash
# Create namespace for frontend
kubectl create namespace frontend

# Deploy frontend using Helm chart
helm install todo-frontend ./helm-charts/todo-chatbot-frontend \
  --namespace frontend \
  --set image.repository="your-docker-repo/todo-frontend" \
  --set image.tag="latest" \
  --set replicaCount=2
```

### 6. Configure Dapr Components
```bash
# Apply Dapr component configurations
kubectl apply -f specs/deployment/dapr/components/
```

### 7. Set Up Ingress
```bash
# Enable ingress addon if not already enabled
kubectl apply -f https://raw.githubusercontent.com/kubernetes/ingress-nginx/controller-v1.1.1/deploy/static/provider/do/deploy.yaml

# Apply ingress configuration
kubectl apply -f ./manifests/ingress.yaml
```

### 8. Verify Deployment
```bash
# Check all pods are running
kubectl get pods --all-namespaces

# Check services are accessible
kubectl get svc --all-namespaces

# Check Dapr sidecars are injected
kubectl get pods -l app=todo-backend -n backend -o yaml | grep dapr.io/enabled

# Port-forward to test backend API
kubectl port-forward -n backend svc/todo-backend 8000:80
```

## Environment Variables

For local development, create a `.env` file with these variables:

```env
DB_URL=postgresql://username:password@ep-xxxx.us-east-1.aws.neon.tech/dbname?sslmode=require
JWT_SECRET=your-super-secret-jwt-key-here
KAFKA_BROKER_URL=localhost:9092
NOTIFICATION_EMAIL_API_KEY=your-email-service-api-key
NOTIFICATION_SMS_API_KEY=your-sms-service-api-key
```

## Running Locally

### Backend
```bash
cd backend
pip install -r requirements.txt
python -m pytest  # Run tests
python -m uvicorn src.main:app --reload  # Start server
```

### Frontend
```bash
cd frontend
npm install
npm test  # Run tests
npm run dev  # Start development server
```

## Troubleshooting

1. **Pods stuck in Pending state**: Check if node pools have sufficient resources
2. **Connection timeouts**: Verify database connection string and network policies
3. **Dapr sidecar not injected**: Ensure Dapr is initialized and annotations are correct
4. **Kafka connectivity issues**: Check if Kafka is running and accessible via the service name