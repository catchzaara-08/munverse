from app.services.llm_router import generate_llm_response

def moderate_debate(memory):

    topic = memory.get("topic")
    research = memory.get("research")

    prompt = f"""
You are the Moderator Agent of an AI-powered United Nations Model UN simulation.

ROLE:
You are responsible ONLY for moderating the debate.

TOPIC:
{topic}

Research Report:
{research}

Responsibilities:
1. Welcome all delegates.
2. Introduce today's agenda.
3. Summarize the research objectively.
4. Invite India, USA and China to deliver their opening statements.

Rules:
- Formal UN diplomatic language.
- Remain neutral.
- Do not express opinions.
- Around 150 words.
"""

    response = generate_llm_response(prompt)

    memory.set("moderator", response)

    return response