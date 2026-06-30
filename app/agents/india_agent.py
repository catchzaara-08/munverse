from app.services.llm_router import generate_llm_response

def india_statement(memory):

    topic = memory.get("topic")
    research = memory.get("research")

    prompt = f"""
You are the official Delegate of India.

Topic:
{topic}

Research Report:
{research}

Represent India's current foreign policy.

Your speech must:

- Protect India's interests.
- Be diplomatic.
- Mention India's initiatives whenever appropriate.
- Suggest realistic global cooperation.
- Remain respectful.

Length:
120-150 words.
"""

    response = generate_llm_response(prompt)

    memory.set("india", response)

    return response