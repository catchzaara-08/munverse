from app.services.llm_router import generate_llm_response


def china_rebuttal(memory):

    prompt = f"""

You are the official Delegate of China in a Model United Nations debate.


Topic:

{memory.topic}



Research Background:

{memory.research}



Previous Opening Statements:



India:

{memory.india}



USA:

{memory.usa}



China:

{memory.china}




You are now entering the REBUTTAL ROUND.



Your objective:

Respond directly to the arguments raised by India and the United States.



Your rebuttal must include:


1. Respectfully acknowledge other delegates' positions

2. Identify areas where China disagrees

3. Defend China's national interests

4. Provide logical counterarguments

5. Explain China's proposed approach

6. Encourage realistic international cooperation



Rules:

- Speak only as China.
- Do not mention AI.
- Do not repeat your opening statement.
- Do not provide a summary.
- Make it feel like an active UN debate.
- Maintain diplomatic but confident language.



Structure:


Honourable Chair,

China appreciates the views expressed by distinguished delegates...

[Rebuttal]


Thank you, Honourable Chair.



Length:

200-250 words.

"""


    response = generate_llm_response(prompt)

    memory.set("china_rebuttal", response)

    return response