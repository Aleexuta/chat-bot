from app.models.session_models import Message, SessionStartEndResponse
from app.storage.redis import get_Redis_history, get_redis, create_Redis_connection,is_Redis_session_active, add_Redis_message, end_Redis_session

session_id_global=0
redis=get_redis()

def create_session():
    global session_id_global
    session_id_global += 1
    print(f"Creating session with session_id: {session_id_global}")
    return create_Redis_connection(session_id_global)
 


def end_session(session_id):
    print(f"Ending session: {session_id}")
    return end_Redis_session(session_id)
    #end the session (this is just a placeholder)

def is_valid_session(session_id):
    # Placeholder for session validation logic
    return is_Redis_session_active(session_id)


def add_message_to_history(message: Message):
    #TODO adauga mesajul la istoricul sesiunii in redis
    print(f"[BOT {message.isBot} :Adding message to history for session {message.session_id}: {message.message}")
    #add the message to the session history (this is just a placeholder)
    add_Redis_message(message)

def generate_response(message: Message):
    print(f"Generating response for session {message.session_id} and message: {message.message}")
    #generate a response based on the message and session history (this is just a placeholder)
    return {"session_id": message.session_id, "response": message.message, "isBot": True}  # reverse the message as a dummy response

def get_history(session_id,number_of_messages=10):
    print(f"Getting history for session_id: {session_id}")
    return get_Redis_history(session_id, number_of_messages)