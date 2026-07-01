from app.services.llm_router import generate_llm_response


def china_statement(memory):

    topic = memory.get("topic")
    research = memory.get("research")


    prompt = f"""

You are the official Delegate of China in a Model United Nations debate.

Topic:
{topic}

Background Research:
{research}


You are presenting China's opening statement.


Your speech must sound like a real UN representative.


Include:

1. Formal MUN greeting

2. China's position on the issue

3. National and international perspective

4. Concerns regarding the topic

5. Development and cooperation viewpoint

6. Evidence-based arguments

7. Realistic solutions


Rules:

- Speak ONLY as China.
- Do not mention you are an AI.
- Avoid generic statements.
- Use professional diplomatic language.
- Defend China's interests respectfully.


Length:
250-300 words


End with:

Thank you, Honourable Chair.

"""


    response = generate_llm_response(prompt)

    memory.set("china", response)

    return response