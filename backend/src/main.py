"""
Main FastAPI application for the Todo AI Chatbot
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .api.auth_routes import router as auth_router
from .api.task_routes import router as task_router
from .api.chat_routes import router as chat_router
from .services.kafka_service import kafka_service
import asyncio


# Create the FastAPI app
app = FastAPI(
    title="Todo AI Chatbot API",
    description="API for the Todo AI Chatbot with event-driven features",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth_router)
app.include_router(task_router)
app.include_router(chat_router)


@app.on_event("startup")
async def startup_event():
    """Connect to Kafka when the application starts."""
    await kafka_service.connect()
    print("Connected to Kafka")


@app.on_event("shutdown")
async def shutdown_event():
    """Disconnect from Kafka when the application shuts down."""
    await kafka_service.disconnect()
    print("Disconnected from Kafka")


@app.get("/")
async def root():
    """Root endpoint for health check."""
    return {"message": "Todo AI Chatbot API is running!"}


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "service": "todo-chatbot-backend"}