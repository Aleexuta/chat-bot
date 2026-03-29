from requests import session

from app.models.session_models import Message, SessionHistoryRequest
import app.services.session_service as session_service
from app.services.mock_worker import mock_worker_generate_response

def create_chatbot_session():
    session_id = session_service.create_session()
    print(f"Created new chatbot session: {session_id}")
    return {"session_id": session_id}

def end_chatbot_session(session_id):
    print(f"Ending chatbot session: {session_id}")
    session_service.end_session(session_id)
    return {"session_id": session_id}

def process_message(message: Message):
    print(f"Message sent to chatbot {message.session_id}: {message.message}")
    #send the message to the chatbot and get a response (this is just a placeholder)
    if not session_service.is_valid_session(message.session_id):
        raise ValueError("Invalid session")
    
    session_service.add_message_to_history(message)
    #TODO: Implement actual chatbot logic here. For now, we just reverse the message as a dummy response.
    bot_response = mock_worker_generate_response(message.message)
    
    response = Message(session_id=message.session_id, message=bot_response, isBot=True)
    print(f"Generated response for session {message.session_id}: {response.message}")
    session_service.add_message_to_history(response)

    #return the response from the chatbot (this is just a placeholder)
    return session_service.generate_response(response)


def get_session_history(request: SessionHistoryRequest):
    print(f"Getting session history for session_id: {request.session_id}")
    if not session_service.is_valid_session(request.session_id):
        raise ValueError("Invalid session")
    return session_service.get_history(request.session_id, request.number_of_messages)