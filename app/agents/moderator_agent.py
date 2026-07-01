from app.services.llm_router import generate_llm_response


def moderate_debate(memory):

    topic = memory.get("topic")
    research = memory.get("research")


    prompt = f"""

You are the Chairperson/Moderator of a United Nations Model Assembly debate.

Topic:
{topic}


Research Background:
{research}


You are opening the official UN session.


Your speech should include:

1. Welcome all distinguished delegates

2. Introduce the agenda

3. Explain the importance of the issue

4. Briefly summarize the global situation

5. Remind delegates to maintain diplomatic discussion

6. Invite India, USA and China to present their opening statements


Rules:

- You are neutral.
- Do not support any country.
- Sound like an actual MUN chairperson.
- Do not sound like an AI assistant.


Length:
150-200 words.


End with:

The floor is now open for delegate statements.

"""


    response = generate_llm_response(prompt)

    memory.set("moderator", response)

    return response