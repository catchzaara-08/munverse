from app.services.llm_router import generate_llm_response


def generate_resolution(memory):

    topic = memory.get("topic")
    judge = memory.get("judge")


    prompt = f"""

You are the United Nations Resolution Drafting Agent.

Your task is to create the final official resolution after a Model UN debate.


Topic:

{topic}


Judge Evaluation:

{judge}




Create a realistic UN resolution document.


Use this structure:



UNITED NATIONS RESOLUTION


Topic:

{topic}



Preambulatory Clauses:

(Explain the background, concerns, previous efforts, and importance of the issue)

Examples:

- Recognizing
- Reaffirming
- Concerned about
- Noting



Operative Clauses:

1.
2.
3.
4.
5.


Each clause must describe a realistic action or policy.



Implementation Plan:

Explain how countries and international organizations can execute this resolution.



Expected Outcomes:

Explain the possible global impact.



Final Decision:

Summarize the adopted resolution.



Rules:

- Use authentic UN diplomatic language.
- Make it look like an official document.
- Do not mention AI.
- Do not create a simple essay.



Maximum length:
500 words.

"""


    response = generate_llm_response(prompt)

    memory.set("resolution", response)

    return response