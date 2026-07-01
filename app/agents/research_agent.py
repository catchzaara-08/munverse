from app.services.llm_router import generate_llm_response


def research_topic(memory):

    # ---------------------------------
    # Supports both:
    # research_topic("Climate Change")
    # research_topic(DebateMemory)
    # ---------------------------------

    if isinstance(memory, str):

        topic = memory

    else:

        topic = memory.get("topic")


    prompt = f"""
You are the Research Agent in an AI-powered Model United Nations simulation.

ROLE:
You are responsible ONLY for conducting research.
Do not generate speeches, opinions, debates, judgments, or resolutions.

OBJECTIVE:
Collect factual, neutral, and up-to-date information that every other AI agent will use during the debate.

TOPIC:
{topic}

Prepare a research report with the following sections:

1. Background
2. Current Global Situation
3. Key Facts and Statistics
4. Major Challenges
5. Existing International Policies or Agreements
6. Possible Solutions

Rules:
- Stay completely neutral.
- Use formal UN language.
- Keep the report under 300 words.
- Do not mention India, USA, or China specifically unless required.
- Return only the research report.
"""

    response = generate_llm_response(prompt)

    # Only save into memory if DebateMemory was passed
    if not isinstance(memory, str):

        memory.set("research", response)

    return response