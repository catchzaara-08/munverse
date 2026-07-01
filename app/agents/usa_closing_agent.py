from app.services.llm_router import generate_llm_response


def usa_closing(memory):

    prompt = f"""

You are the official Delegate of the United States in a Model United Nations debate.


Topic:

{memory.topic}



USA Opening Statement:

{memory.usa}



USA Rebuttal:

{memory.usa_rebuttal}




You are delivering the FINAL CLOSING STATEMENT of the United States.



Include:


1. Final position of the United States

2. Key arguments defended during the debate

3. Areas where cooperation is possible

4. One final realistic international action

5. Strong diplomatic conclusion



Rules:

- Speak only as the USA delegate.
- Do not mention AI.
- Do not summarize mechanically.
- Sound like a real UN representative.
- Be diplomatic and confident.



Structure:


Honourable Chair,

Distinguished delegates,

[Closing Statement]


Thank you, Honourable Chair.



Length:

150-200 words.

"""


    response = generate_llm_response(prompt)

    memory.set("usa_closing", response)

    return response