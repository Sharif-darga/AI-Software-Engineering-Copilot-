from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI(
    title="AI Software Engineering Copilot",
    description="RAG based AI assistant for understanding codebases",
    version="1.0"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "message": "AI Code Copilot API running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }