from app.services.llm_router import generate_llm_response


def india_rebuttal(memory):

    prompt = f"""
You are the official delegate of India in a United Nations debate.

Topic:
{memory.topic}

Research Summary:
{memory.research}

Opening Statements:

India:
{memory.india}

USA:
{memory.usa}

China:
{memory.china}

Your task:

1. Respond respectfully to the USA and China.
2. Defend India's earlier position.
3. Address any disagreements diplomatically.
4. Suggest possible areas of cooperation.

Keep the response between 120-150 words.
Maintain a professional UN diplomatic tone.
"""

    return generate_llm_response(prompt)