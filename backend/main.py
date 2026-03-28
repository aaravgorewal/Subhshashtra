import os
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from qdrant_wrapper import get_qdrant_client
from agents.orchestrator import MASOrchestrator

# Load environment variables
load_dotenv()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize with proper Qdrant Cloud client
qdrant = get_qdrant_client()
mas = MASOrchestrator(qdrant.client)

@app.post("/chat")
async def chat(data: dict):
    result = mas.process_chat(data["user_id"], data["message"])
    return result


if __name__ == "__main__":
    import uvicorn
    host = os.getenv("SERVER_HOST", "0.0.0.0")
    port = int(os.getenv("SERVER_PORT", "8000"))
    uvicorn.run(app, host=host, port=port)
