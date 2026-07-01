from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import threading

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
# GLOBAL MEMORY
# ==========================================

debate_sessions = {}

# ==========================================
# HOME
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
# HEALTH
# ==========================================

@app.get("/health")
def health():
    return {
        "status": "Healthy",
        "backend": "FastAPI",
        "service": "MUNVerse API"
    }

# ==========================================
# RESEARCH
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
# BACKGROUND DEBATE
# ==========================================

def run_background(topic):

    memory = run_debate(topic)

    debate_sessions[topic] = memory

# ==========================================
# DEBATE
# ==========================================

@app.get("/debate/{topic}")
def debate(topic: str):

    # First request -> start debate
    if topic not in debate_sessions:

        debate_sessions[topic] = {
            "topic": topic,
            "currentSpeaker": "Research Agent",
            "currentAgent": "Research Agent",
            "status": "Starting Debate",
            "stage": "Research",
            "progress": 0,
            "logs": [],
            "research": "",
            "moderator": "",
            "india": "",
            "usa": "",
            "china": "",
            "india_rebuttal": "",
            "usa_rebuttal": "",
            "china_rebuttal": "",
            "india_closing": "",
            "usa_closing": "",
            "china_closing": "",
            "judge": "",
            "resolution": ""
        }

        thread = threading.Thread(
            target=run_background,
            args=(topic,),
            daemon=True
        )

        thread.start()

    return {
        "success": True,
        "simulation": debate_sessions[topic]
    }