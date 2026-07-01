from app.services.llm_router import generate_llm_response


def judge_debate(memory):


    prompt = f"""

You are the Chief Judge of a Model United Nations competition.


Topic:

{memory.topic}


The debate included these delegates:


INDIA OPENING:
{memory.india}


USA OPENING:
{memory.usa}


CHINA OPENING:
{memory.china}



REBUTTALS:

INDIA:
{memory.india_rebuttal}


USA:
{memory.usa_rebuttal}


CHINA:
{memory.china_rebuttal}



CLOSING STATEMENTS:

INDIA:
{memory.india_closing}


USA:
{memory.usa_closing}


CHINA:
{memory.china_closing}




Evaluate this debate like an official MUN judge.


Consider:

- Argument strength
- Evidence usage
- Diplomatic ability
- Rebuttal effectiveness
- Feasibility of solutions
- Understanding of the topic



Return exactly this format:


MUN JUDGE VERDICT


INDIA DELEGATE

Argument Score:
Evidence Score:
Diplomacy Score:

Strengths:

Weaknesses:



USA DELEGATE

Argument Score:
Evidence Score:
Diplomacy Score:

Strengths:

Weaknesses:



CHINA DELEGATE

Argument Score:
Evidence Score:
Diplomacy Score:

Strengths:

Weaknesses:



FINAL WINNER:

Reason:


Keep the tone professional and unbiased.

"""


    response = generate_llm_response(prompt)

    return response