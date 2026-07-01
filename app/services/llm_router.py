from app.services.gemini_service import generate_response
from app.services.groq_service import generate_groq_response

def generate_llm_response(prompt):

    print("Trying Gemini...")

    response = generate_response(prompt)

    if response:
        return response

    print("Gemini unavailable. Switching to Groq...")

    response = generate_groq_response(prompt)

    if response:
        return response

    return "AI services are currently unavailable."