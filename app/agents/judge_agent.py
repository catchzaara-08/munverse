from app.services.llm_router import generate_llm_response


def judge_debate(memory):

    prompt = f"""
You are the Chief Judge of a United Nations Model UN debate.

Topic:
{memory.topic}

Research Summary:
{memory.research}

==============================
OPENING STATEMENTS
==============================

India:
{memory.india}

USA:
{memory.usa}

China:
{memory.china}

==============================
REBUTTAL ROUND
==============================

India:
{memory.india_rebuttal}

USA:
{memory.usa_rebuttal}

China:
{memory.china_rebuttal}

==============================
CLOSING STATEMENTS
==============================

India:
{memory.india_closing}

USA:
{memory.usa_closing}

China:
{memory.china_closing}

==============================

Evaluate the complete debate.

Your evaluation should include:

1. Summary of each country's overall position.

2. Quality of the opening statements.

3. Effectiveness of the rebuttals.

4. Strength of the closing statements.

5. Diplomatic conduct of each delegate.

6. Strengths of each delegate.

7. Weaknesses of each delegate.

8. Which delegate presented the strongest overall case and why.

9. Practicality of the proposed solutions.

10. Final verdict.

Remain completely neutral.

Keep the response between 300-400 words.

Use a professional United Nations tone.
"""

    return generate_llm_response(prompt)