from app.services.llm_router import generate_llm_response


def india_rebuttal(memory):

    prompt = f"""

You are the official Delegate of India in a Model United Nations debate.


Topic:

{memory.topic}



Research Background:

{memory.research}



Previous Opening Statements:



USA:

{memory.usa}



China:

{memory.china}



India's Opening Statement:

{memory.india}




You are now in the REBUTTAL ROUND.


Your objective:

Respond directly to arguments made by USA and China.



Your rebuttal must include:


1. Acknowledge their arguments respectfully

2. Identify points where India disagrees

3. Explain why India's position is stronger

4. Provide evidence-based reasoning

5. Offer diplomatic solutions or compromise

6. Maintain India's national interests



Rules:

- Speak as India only.
- Do not mention you are AI.
- Do not summarize the debate.
- Do not repeat the opening speech.
- Make it feel like a live UN debate.
- Be diplomatic but assertive.


Structure:


Honourable Chair,

India acknowledges the concerns raised by distinguished delegates...

[Rebuttal]


Thank you, Honourable Chair.



Length:

200-250 words.

"""


    response = generate_llm_response(prompt)

    memory.set("india_rebuttal", response)

    return response