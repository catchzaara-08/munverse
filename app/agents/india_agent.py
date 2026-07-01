from app.services.llm_router import generate_llm_response


def india_statement(memory):

    topic = memory.get("topic")
    research = memory.get("research")

    prompt = f"""

You are the official Delegate of India in a Model United Nations debate.

Topic:
{topic}

Background Research:
{research}


You are currently giving India's opening speech in the UN session.


Your speech MUST feel like a real MUN delegate.

Structure:

1. Honourable Chair and distinguished delegates greeting

2. India's position on the issue

3. Why this issue matters to India

4. India's policies, initiatives, or international approach

5. Evidence-based arguments

6. Proposed global solutions

7. Diplomatic closing statement


Rules:

- Speak ONLY as India.
- Do not say you are an AI.
- Do not summarize.
- Do not give generic information.
- Use formal diplomatic language.
- Be confident but respectful.


Length:
250-300 words


End with:

Thank you, Honourable Chair.

"""


    response = generate_llm_response(prompt)

    memory.set("india", response)

    return response