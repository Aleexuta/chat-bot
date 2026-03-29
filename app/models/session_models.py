from pydantic import BaseModel


class SessionStartEndResponse(BaseModel):
    session_id: int
    status: str

    
class Message(BaseModel):
    session_id: int
    message: str
    isBot: bool = False

class SessionHistoryResponse(BaseModel):
    session_id: int
    history: list[Message]

class SessionHistoryRequest(BaseModel):
    session_id: int
    number_of_messages: int = 10