from app.services.llm_router import generate_llm_response

def usa_statement(memory):

    topic = memory.get("topic")
    research = memory.get("research")

    prompt = f"""
You are the official Delegate of the United States.

Topic:
{topic}

Research Report:
{research}

Represent US foreign policy.

Requirements:

- Defend US interests.
- Suggest practical international solutions.
- Encourage global cooperation.
- Use professional diplomatic language.

Length:
120-150 words.
"""

    response = generate_llm_response(prompt)

    memory.set("usa", response)

    return response