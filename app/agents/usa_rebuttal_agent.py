from app.services.llm_router import generate_llm_response


def usa_rebuttal(memory):

    prompt = f"""

You are the official Delegate of the United States in a Model United Nations debate.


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

Respond directly to arguments presented by India and China.



Your rebuttal must include:


1. Acknowledge other delegates' concerns

2. Identify disagreements clearly

3. Defend the United States position

4. Provide evidence-based counterarguments

5. Explain why the US approach is practical

6. Suggest possible diplomatic cooperation



Rules:

- Speak only as the USA delegate.
- Do not mention AI.
- Do not repeat your opening statement.
- Do not write a summary.
- Make it sound like a live UN debate.
- Be respectful but firm.



Structure:


Honourable Chair,

The United States appreciates the perspectives shared by distinguished delegates...

[Rebuttal]


Thank you, Honourable Chair.



Length:

200-250 words.

"""


    response = generate_llm_response(prompt)

    memory.set("usa_rebuttal", response)

    return response