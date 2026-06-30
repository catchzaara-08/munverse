from app.services.llm_router import generate_llm_response

def generate_resolution(memory):

    topic = memory.get("topic")
    judge = memory.get("judge")

    prompt = f"""
You are the Resolution Agent of an AI-powered United Nations simulation.

Topic:
{topic}

Judge's Report:
{judge}

Draft an official UN Resolution.

Structure:

Resolution Title

Background

Objectives

Proposed Actions

Implementation Plan

Expected Outcomes

Conclusion

Use authentic UN diplomatic language.

Maximum 300 words.
"""

    response = generate_llm_response(prompt)

    memory.set("resolution", response)

    return response