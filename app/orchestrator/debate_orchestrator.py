import time

from app.memory.debate_memory import DebateMemory
from app.config.fallbacks import *

from app.agents.research_agent import research_topic
from app.agents.moderator_agent import moderate_debate

# Opening Statement Agents
from app.agents.india_agent import india_statement
from app.agents.usa_agent import usa_statement
from app.agents.china_agent import china_statement

# Rebuttal Agents
from app.agents.india_rebuttal_agent import india_rebuttal
from app.agents.usa_rebuttal_agent import usa_rebuttal
from app.agents.china_rebuttal_agent import china_rebuttal

# Closing Statement Agents
from app.agents.india_closing_agent import india_closing
from app.agents.usa_closing_agent import usa_closing
from app.agents.china_closing_agent import china_closing

# Final Agents
from app.agents.judge_agent import judge_debate
from app.agents.resolution_agent import generate_resolution


def safe_call(agent_function, memory, fallback):
    try:
        result = agent_function(memory)

        if (
            result is None
            or "Gemini Error" in str(result)
            or "RESOURCE_EXHAUSTED" in str(result)
        ):
            return fallback

        return result

    except Exception as e:
        print(f"{agent_function.__name__} FAILED: {e}")
        return fallback


def update_memory(memory, speaker, agent, stage, status, progress):
    memory.currentSpeaker = speaker
    memory.currentAgent = agent
    memory.stage = stage
    memory.status = status
    memory.progress = progress

    memory.logs.append(f"{agent} started.")

    if agent not in memory.completed_agents:
        memory.completed_agents.append(agent)


def run_debate(topic):

    print("========== DEBATE STARTED ==========")

    memory = DebateMemory(topic)

    # ==========================
    # Research
    # ==========================

    print("Research Agent Running...")

    update_memory(
        memory,
        "Research",
        "Research Agent",
        "Research",
        "Research in Progress",
        5
    )

    memory.research = safe_call(
        research_topic,
        memory,
        RESEARCH_FALLBACK,
    )

    time.sleep(1)

    # ==========================
    # Moderator
    # ==========================

    print("Moderator Agent Running...")

    update_memory(
        memory,
        "Moderator",
        "Moderator Agent",
        "Opening",
        "Moderator Speaking",
        10
    )

    memory.moderator = safe_call(
        moderate_debate,
        memory,
        MODERATOR_FALLBACK,
    )

    time.sleep(1)

    # ==========================
    # India Opening
    # ==========================

    print("India Opening Statement...")

    update_memory(
        memory,
        "India",
        "India Delegate Agent",
        "Opening Statements",
        "India Speaking",
        20
    )

    memory.india = safe_call(
        india_statement,
        memory,
        INDIA_FALLBACK,
    )

    time.sleep(1)

    # ==========================
    # USA Opening
    # ==========================

    print("USA Opening Statement...")

    update_memory(
        memory,
        "USA",
        "USA Delegate Agent",
        "Opening Statements",
        "USA Speaking",
        30
    )

    memory.usa = safe_call(
        usa_statement,
        memory,
        USA_FALLBACK,
    )

    time.sleep(1)

    # ==========================
    # China Opening
    # ==========================

    print("China Opening Statement...")

    update_memory(
        memory,
        "China",
        "China Delegate Agent",
        "Opening Statements",
        "China Speaking",
        40
    )

    memory.china = safe_call(
        china_statement,
        memory,
        CHINA_FALLBACK,
    )

    time.sleep(1)

    # ==========================
    # India Rebuttal
    # ==========================

    print("India Rebuttal...")

    update_memory(
        memory,
        "India",
        "India Rebuttal Agent",
        "Rebuttal Round",
        "India Rebuttal",
        50
    )

    memory.india_rebuttal = safe_call(
        india_rebuttal,
        memory,
        INDIA_REBUTTAL_FALLBACK,
    )

    time.sleep(1)

    # ==========================
    # USA Rebuttal
    # ==========================

    print("USA Rebuttal...")

    update_memory(
        memory,
        "USA",
        "USA Rebuttal Agent",
        "Rebuttal Round",
        "USA Rebuttal",
        60
    )

    memory.usa_rebuttal = safe_call(
        usa_rebuttal,
        memory,
        USA_REBUTTAL_FALLBACK,
    )

    time.sleep(1)

    # ==========================
    # China Rebuttal
    # ==========================

    print("China Rebuttal...")

    update_memory(
        memory,
        "China",
        "China Rebuttal Agent",
        "Rebuttal Round",
        "China Rebuttal",
        70
    )

    memory.china_rebuttal = safe_call(
        china_rebuttal,
        memory,
        CHINA_REBUTTAL_FALLBACK,
    )

    time.sleep(1)

    # ==========================
    # India Closing
    # ==========================

    print("India Closing Statement...")

    update_memory(
        memory,
        "India",
        "India Closing Agent",
        "Closing Statements",
        "India Closing",
        78
    )

    memory.india_closing = safe_call(
        india_closing,
        memory,
        INDIA_CLOSING_FALLBACK,
    )

    time.sleep(1)

    # ==========================
    # USA Closing
    # ==========================

    print("USA Closing Statement...")

    update_memory(
        memory,
        "USA",
        "USA Closing Agent",
        "Closing Statements",
        "USA Closing",
        84
    )

    memory.usa_closing = safe_call(
        usa_closing,
        memory,
        USA_CLOSING_FALLBACK,
    )

    time.sleep(1)

    # ==========================
    # China Closing
    # ==========================

    print("China Closing Statement...")

    update_memory(
        memory,
        "China",
        "China Closing Agent",
        "Closing Statements",
        "China Closing",
        90
    )

    memory.china_closing = safe_call(
        china_closing,
        memory,
        CHINA_CLOSING_FALLBACK,
    )

    time.sleep(1)

    # ==========================
    # Judge
    # ==========================

    print("Judge Agent Running...")

    update_memory(
        memory,
        "Judge",
        "Judge Agent",
        "Evaluation",
        "Judge Evaluating",
        96
    )

    memory.judge = safe_call(
        judge_debate,
        memory,
        JUDGE_FALLBACK,
    )

    time.sleep(1)

    # ==========================
    # Resolution
    # ==========================

    print("Resolution Agent Running...")

    update_memory(
        memory,
        "Resolution",
        "Resolution Agent",
        "Resolution Generation",
        "Generating Resolution",
        100
    )

    memory.resolution = safe_call(
        generate_resolution,
        memory,
        RESOLUTION_FALLBACK,
    )

    memory.status = "Debate Completed"
    memory.logs.append("Simulation completed successfully.")

    print("========== DEBATE FINISHED ==========")

    return memory.to_dict()