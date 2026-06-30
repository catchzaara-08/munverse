from app.services.llm_router import generate_llm_response


def usa_rebuttal(memory):

    prompt = f"""
You are the official delegate of the United States.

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

1. Respond diplomatically to India and China.
2. Defend the United States' position.
3. Clarify any misunderstandings.
4. Encourage practical international cooperation.

Keep the response between 120-150 words.
Maintain a professional UN diplomatic tone.
"""

    return generate_llm_response(prompt)