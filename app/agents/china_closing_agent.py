from app.services.llm_router import generate_llm_response


def china_closing(memory):

    prompt = f"""

You are the official Delegate of China in a Model United Nations debate.


Topic:

{memory.topic}



China Opening Statement:

{memory.china}



China Rebuttal:

{memory.china_rebuttal}




You are delivering China's FINAL CLOSING STATEMENT.



Include:


1. China's final position

2. Main arguments defended

3. Importance of international cooperation

4. Final recommendation for the global community

5. Formal UN conclusion



Rules:

- Speak only as China.
- Do not mention AI.
- Do not repeat previous speeches.
- Sound like a real diplomatic representative.
- Maintain professional UN tone.



Structure:


Honourable Chair,

Distinguished delegates,

[Closing Statement]


Thank you, Honourable Chair.



Length:

150-200 words.

"""


    response = generate_llm_response(prompt)

    memory.set("china_closing", response)

    return response