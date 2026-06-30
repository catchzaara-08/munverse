from app.services.llm_router import generate_llm_response


def usa_closing(memory):

    prompt = f"""
You are the official delegate of the United States.

Topic:
{memory.topic}

Research:
{memory.research}

Opening Statement:
{memory.usa}

Rebuttal:
{memory.usa_rebuttal}

Provide the USA's closing statement.

Your response should:

1. Summarize the USA's position.

2. Mention areas of cooperation.

3. Recommend one final global action.

4. End with a diplomatic conclusion.

Keep it between 100-120 words.
"""

    return generate_llm_response(prompt)