---
id: 0001
title: Todo AI Chatbot Phase V Setup
stage: general
date: 2026-02-10
surface: agent
model: unspecified
feature: none
branch: master
user: Zahida Raees
command: /sp.phr
labels: ["cloud-deployment", "kubernetes", "event-driven", "todo-chatbot"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - history/prompts/general/0001-todo-ai-chatbot-phase-v.general.prompt.md
tests:
 - none
---

## Prompt

Project: Todo AI Chatbot – Phase V (Advanced Cloud Deployment)

Core Principles:
- Spec-Driven Development: All manifests, Helm charts, and integrations must originate from specs refined until Claude Code generates correct output.
- Cloud-Native Discipline: Every service must be containerized, orchestrated, and reproducible on DigitalOcean Kubernetes (DOKS).
- Event-Driven Architecture: Kafka topics and Dapr bindings must govern communication between services.
- Security & Isolation: JWT-based authentication enforced across all endpoints; secrets managed via Kubernetes secrets.
- Observability & Reliability: Logs, metrics, and health checks must be visible through kubectl-ai and kagent.

Key Standards:
- All deployments defined in Helm charts generated from specs.
- Kafka topics standardized: `task.created`, `task.updated`, `task.completed`, `task.reminder`.
- Dapr sidecars required for service-to-service communication.
- Database migrations tracked and versioned in `/specs/database`.
- GitHub monorepo structure maintained with `/frontend`, `/backend`, `/specs`, and Helm charts.

Constraints:
- No manual coding; all manifests, charts, and integrations must be generated via Claude Code + Spec-Kit Plus.
- Deployment must run successfully on DigitalOcean Kubernetes (DOKS).
- Event-driven features (reminders, recurring tasks) must be functional via Kafka.
- Demo video ≤ 90 seconds showing cloud deployment and event-driven features.

Success Criteria:
- Chatbot deployed and accessible via public endpoint on DOKS.
- Kafka + Dapr integration verified with live event flow (e.g., reminder firing).
- Helm charts reproducible from specs with zero manual edits.
- Logs and metrics visible through kubectl-ai/kagent.
- Demo video accepted by judges and project submission complete.

## Response snapshot

Creating PHR for the Todo AI Chatbot Phase V project setup. This project involves advanced cloud deployment with specific requirements around spec-driven development, cloud-native discipline, event-driven architecture using Kafka and Dapr, security measures, and observability.

## Outcome

- ✅ Impact: Project context and requirements documented for Phase V Todo AI Chatbot deployment
- 🧪 Tests: none
- 📁 Files: Created PHR documenting project setup
- 🔁 Next prompts: Implementation of cloud deployment, creation of Helm charts, Kafka/Dapr integration
- 🧠 Reflection: Structured approach to cloud-native deployment with event-driven architecture is essential for success

## Evaluation notes (flywheel)

- Failure modes observed: None at this stage; successfully created PHR for project setup
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Begin implementation of cloud deployment components