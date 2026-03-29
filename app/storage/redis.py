from app.models.session_models import Message, SessionStartEndResponse
from redis import Redis


redis_client = None
def create_Redis():
    global redis_client
    redis_client = Redis(host='127.0.0.1', port=6379, db=0,decode_responses=True,        socket_connect_timeout=2,
        socket_timeout=2)
    
    redis_client.ping()  # testăm conexiunea la Redis
    print("Connected to Redis successfully!")
    return redis_client


def get_redis():
    global redis_client
    if redis_client is None:
        return Exception("Redis client not initialized. Call create_Redis() first.")
    return redis_client


def session_exists(session_id):
    global redis_client
    if redis_client is None:
        return Exception("Redis client not initialized. Call create_Redis() first.")
   
    meta_key = f"session:{session_id}:meta"
    return redis_client.exists(meta_key)

def is_Redis_session_active(session_id):
    #TODO return the Redis connection object
    global redis_client
    if redis_client is None:
        return Exception("Redis client not initialized. Call create_Redis() first.")
    meta_key = f"session:{session_id}:meta"
    if session_exists(session_id):
        status = redis_client.hget(meta_key, "status")
        print(f"Session {session_id} status in Redis: {status}")
        if status == "active":
            return True
        return Exception(f"Session {session_id} is not active")
    return Exception(f"Session {session_id} does not exist")
def create_Redis_connection(session_id):
    #TODO create a connection to Redis and return the connection object
    global redis_client
    if redis_client is None:
        return Exception("Redis client not initialized. Call create_Redis() first.")
    if session_exists(session_id):
        return Exception(f"Session {session_id} already exists")
    print(f"Creating Redis session for session_id: {session_id}")
    
    meta_key = f"session:{session_id}:meta"
    redis_client.hset(meta_key, mapping={"status": "active"})
    redis_client.expire(meta_key, 3600)  # seteaza expirarea la 1 ora
    print(f"Created Redis session for session_id: {session_id} with meta key: {meta_key}")
    return SessionStartEndResponse(session_id=session_id, status="active")

def add_Redis_message(message: Message):
    #add the message to the session history (this is just a placeholder)
    global redis_client
    if redis_client is None:
        return Exception("Redis client not initialized. Call create_Redis() first.")
   
    history_key = f"session:{message.session_id}:history"
    message_data = {"message": message.message, "isBot": message.isBot}
    redis_client.rpush(history_key, str(message_data))
    redis_client.expire(history_key, 3600)  # seteaza expirarea la


def get_Redis_history(session_id, number_of_messages=10):
    global redis_client
    if redis_client is None:
        return Exception("Redis client not initialized. Call create_Redis() first.")
   
    history_key = f"session:{session_id}:history"
    messages = redis_client.lrange(history_key, -number_of_messages, -1)
    print(messages)
    
    return messages

def end_Redis_session(session_id):
    global redis_client
    if redis_client is None:
        return Exception("Redis client not initialized. Call create_Redis() first.")
   
    #end the session (this is just a placeholder)
    meta_key = f"session:{session_id}:meta"
    if not session_exists(session_id):
        return False
    redis_client.hset(meta_key, "status", "ended")
    return SessionStartEndResponse(session_id=session_id, status="ended")

