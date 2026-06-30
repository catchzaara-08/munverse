from app.services.llm_router import generate_llm_response


def china_rebuttal(memory):

    prompt = f"""
You are the official delegate of China.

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

1. Respond diplomatically to India and the USA.
2. Defend China's position.
3. Address opposing viewpoints respectfully.
4. Promote international cooperation.

Keep the response between 120-150 words.
Maintain a professional UN diplomatic tone.
"""

    return generate_llm_response(prompt)