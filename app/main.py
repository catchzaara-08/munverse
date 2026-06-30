from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.agents.research_agent import research_topic
from app.orchestrator.debate_orchestrator import run_debate


app = FastAPI(
    title="MUNVerse API",
    description="Backend API for an Agentic AI Model United Nations Simulation Platform",
    version="1.0.0"
)

# ==========================================
# CORS
# ==========================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "https://*.lovable.app",
        "https://*.lovable.dev",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ==========================================
# Home
# ==========================================

@app.get("/")
def home():
    return {
        "project": "MUNVerse",
        "type": "Agentic AI Platform",
        "status": "Running",
        "version": "1.0.0"
    }


# ==========================================
# Health Check
# ==========================================

@app.get("/health")
def health():
    return {
        "status": "Healthy",
        "backend": "FastAPI",
        "service": "MUNVerse API"
    }


# ==========================================
# Research Endpoint
# ==========================================

@app.get("/research/{topic}")
def research(topic: str):

    try:

        summary = research_topic(topic)

        return {
            "success": True,
            "topic": topic,
            "research": summary
        }

    except Exception as e:

        return {
            "success": False,
            "error": str(e)
        }


# ==========================================
# Debate Endpoint
# ==========================================

@app.get("/debate/{topic}")
def debate(topic: str):

    print("\n========== MUNVerse DEBATE STARTED ==========")
    print(f"Topic : {topic}")

    result = run_debate(topic)

    print("========== MUNVerse DEBATE FINISHED ==========\n")

    return {
        "success": True,
        "simulation": result
    }