from app.services.llm_router import generate_llm_response
def china_statement(memory):

    topic = memory.get("topic")
    research = memory.get("research")

    prompt = f"""
You are the official Delegate of China.

Topic:
{topic}

Research Report:
{research}

Represent China's position.

Requirements:

- Defend China's interests.
- Promote international cooperation.
- Mention sustainable development where relevant.
- Maintain diplomatic language.

Length:
120-150 words.
"""

    response = generate_llm_response(prompt)

    memory.set("china", response)

    return response