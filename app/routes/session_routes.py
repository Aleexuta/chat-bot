from fastapi import APIRouter, HTTPException
from app.models.session_models import SessionStartEndResponse
import app.services.orchestrator as orchestrator

router = APIRouter(prefix="/sessions", tags=["sessions"])



@router.post("/start")
async def start_session():
    """Start a new session for a user"""
    try:
        print(f"Starting session for session_id:")
        return orchestrator.create_chatbot_session()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/end")
async def end_session(session: SessionStartEndResponse):
    try:
        return orchestrator.end_chatbot_session(session.session_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e)) 
    




    