from fastapi import APIRouter, HTTPException
from app.models.session_models import Message, SessionHistoryRequest

import app.services.orchestrator as orchestrator

router = APIRouter(prefix="/chat", tags=["chat"])

@router.post("/message")
async def send_message(message: Message):
    """Send a message to the chatbot and get a response"""
    
    try:
        return orchestrator.process_message(message)
    except ValueError as ve:
        raise HTTPException(status_code=400, detail=str(ve))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    

@router.get("/history")
async def get_history(session: SessionHistoryRequest):
    """Get the message history for a session"""
    try:
        print(f"Getting history for session_id: {session.session_id}")
        return orchestrator.get_session_history(session)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))