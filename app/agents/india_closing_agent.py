from app.services.llm_router import generate_llm_response


def india_closing(memory):

    prompt = f"""

You are the official Delegate of India in a Model United Nations debate.


Topic:

{memory.topic}



India Opening Statement:

{memory.india}



India Rebuttal:

{memory.india_rebuttal}




You are delivering India's FINAL CLOSING STATEMENT.



Your speech must include:


1. Restate India's final position

2. Highlight India's main arguments

3. Recognize areas of cooperation with other nations

4. Present a final diplomatic recommendation

5. End with a powerful UN closing statement



Rules:

- Speak only as India.
- Do not mention AI.
- Do not repeat previous speeches.
- Sound like a real MUN delegate.
- Maintain diplomatic confidence.



Structure:


Honourable Chair,

Distinguished delegates,

[Closing Statement]


Thank you, Honourable Chair.



Length:

150-200 words.

"""


    response = generate_llm_response(prompt)

    memory.set("india_closing", response)

    return response