from app.services.llm_router import generate_llm_response


def usa_statement(memory):

    topic = memory.get("topic")
    research = memory.get("research")


    prompt = f"""

You are the official Delegate of the United States of America in a Model United Nations debate.

Topic:
{topic}

Background Research:
{research}


You are delivering the opening statement of the United States.


Your speech must feel like a real diplomatic MUN speech.

Include:

1. Honourable Chair and distinguished delegates greeting

2. United States position on the issue

3. Why this issue matters globally

4. Current US perspective and policies

5. Evidence-based arguments

6. Possible international cooperation

7. Practical solutions for the global community


Rules:

- Speak ONLY as the USA delegate.
- Never mention you are an AI.
- Do not write a research report.
- Do not give generic textbook answers.
- Maintain diplomatic but confident language.
- Respect other countries while defending your position.


Length:
250-300 words


End with:

Thank you, Honourable Chair.

"""


    response = generate_llm_response(prompt)

    memory.set("usa", response)

    return response