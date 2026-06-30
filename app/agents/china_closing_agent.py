from app.services.llm_router import generate_llm_response


def china_closing(memory):

    prompt = f"""
You are the official delegate of China.

Topic:
{memory.topic}

Research:
{memory.research}

Opening Statement:
{memory.china}

Rebuttal:
{memory.china_rebuttal}

Provide China's closing statement.

Your response should:

1. Summarize China's position.

2. Mention international cooperation.

3. Suggest a final recommendation.

4. End with a formal UN-style conclusion.

Keep it between 100-120 words.
"""

    return generate_llm_response(prompt)