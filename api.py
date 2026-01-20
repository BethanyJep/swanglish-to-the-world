"""
FastAPI web service for the Swanglish Agent.
Provides REST API endpoints for conversational interaction.
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Optional
from contextlib import asynccontextmanager
import uvicorn
import logging

from agent import SwanglishAgent

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize agent (singleton pattern)
agent: Optional[SwanglishAgent] = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Manage application lifecycle."""
    global agent
    # Startup
    try:
        agent = SwanglishAgent()
        logger.info("Swanglish Agent initialized successfully")
    except Exception as e:
        logger.error(f"Failed to initialize agent: {str(e)}")
        raise
    
    yield
    
    # Shutdown (cleanup if needed)
    logger.info("Shutting down Swanglish Agent")


# Initialize FastAPI app with lifespan
app = FastAPI(
    title="Swanglish Multilingual Agent API",
    description="A conversational AI agent for Swahili-English communication",
    version="1.0.0",
    lifespan=lifespan
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Request/Response models
class ChatRequest(BaseModel):
    """Request model for chat endpoint."""
    message: str
    session_id: Optional[str] = "default"


class ChatResponse(BaseModel):
    """Response model for chat endpoint."""
    response: str
    session_id: str


class HealthResponse(BaseModel):
    """Response model for health check."""
    status: str
    message: str


class HistoryResponse(BaseModel):
    """Response model for conversation history."""
    history: List[Dict[str, str]]
    session_id: str


@app.get("/", response_model=HealthResponse)
async def root():
    """Root endpoint with API information."""
    return HealthResponse(
        status="online",
        message="Swanglish Multilingual Agent API is running"
    )


@app.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint."""
    if agent is None:
        raise HTTPException(status_code=503, detail="Agent not initialized")
    
    return HealthResponse(
        status="healthy",
        message="Agent is ready to serve requests"
    )


@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    Send a message to the agent and get a response.
    
    Args:
        request: ChatRequest with message and optional session_id
        
    Returns:
        ChatResponse with agent's reply
    """
    if agent is None:
        raise HTTPException(status_code=503, detail="Agent not initialized")
    
    if not request.message.strip():
        raise HTTPException(status_code=400, detail="Message cannot be empty")
    
    try:
        response = agent.chat(request.message)
        return ChatResponse(
            response=response,
            session_id=request.session_id
        )
    except Exception as e:
        logger.error(f"Error in chat endpoint: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/history", response_model=HistoryResponse)
async def get_history(session_id: str = "default"):
    """
    Get the conversation history for a session.
    
    Args:
        session_id: Session identifier
        
    Returns:
        HistoryResponse with conversation history
    """
    if agent is None:
        raise HTTPException(status_code=503, detail="Agent not initialized")
    
    try:
        history = agent.get_conversation_history()
        return HistoryResponse(
            history=history,
            session_id=session_id
        )
    except Exception as e:
        logger.error(f"Error getting history: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/clear")
async def clear_history(session_id: str = "default"):
    """
    Clear the conversation history for a session.
    
    Args:
        session_id: Session identifier
        
    Returns:
        Success message
    """
    if agent is None:
        raise HTTPException(status_code=503, detail="Agent not initialized")
    
    try:
        agent.clear_history()
        return {"message": "Conversation history cleared", "session_id": session_id}
    except Exception as e:
        logger.error(f"Error clearing history: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


def main():
    """Run the FastAPI server."""
    print("=" * 60)
    print("Starting Swanglish Agent API Server")
    print("=" * 60)
    print("\nAPI Documentation available at: http://localhost:8000/docs")
    print("API will be available at: http://localhost:8000")
    print("=" * 60)
    
    uvicorn.run(
        "api:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )


if __name__ == "__main__":
    main()
