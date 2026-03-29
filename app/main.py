from fastapi import FastAPI
import uvicorn
from app.routes.session_routes import router as session_router
from app.routes.chat_routes import router as chat_router
from app.storage.redis import create_Redis 

app = FastAPI(    
    title="Speech-to-Speech Chatbot API",
    description="API pentru chatbot cu orchestrator și sesiuni anonime",
    version="1.0.0"
    )


# includem rutele
app.include_router(session_router)
app.include_router(chat_router)

create_Redis()


@app.get("/")
def read_root():
    return {"message": "You are in root, start using the api by going to /api/v1/endpoint"}
@app.get("/sessions")
def read_sessions():
    return {"message": "You are in sessions, start using the api by going to /api/v1/endpoint"}


if __name__ == "__main__":
    create_Redis()

    uvicorn.run(app, host="0.0.0.0", port=8000)