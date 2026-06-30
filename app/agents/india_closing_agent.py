from app.services.llm_router import generate_llm_response


def india_closing(memory):

    prompt = f"""
You are the official delegate of India.

Topic:
{memory.topic}

Research:
{memory.research}

Opening Statement:
{memory.india}

Rebuttal:
{memory.india_rebuttal}

Provide India's closing statement.

Your response should:

1. Summarize India's position.

2. Mention areas where India agrees with other nations.

3. Suggest one final diplomatic recommendation.

4. End with a strong UN-style closing sentence.

Keep the response between 100-120 words.

Maintain a formal diplomatic tone.
"""

    return generate_llm_response(prompt)