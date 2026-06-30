from app.services.gemini_service import generate_response
from app.services.groq_service import generate_groq_response


def generate_llm_response(prompt):

    # ==========================
    # Try Gemini First
    # ==========================

    try:

        print("Using Gemini...")

        return generate_response(prompt)

    except Exception:

        print("Gemini failed. Switching to Groq...")

    # ==========================
    # Try Groq
    # ==========================

    try:

        print("Using Groq...")

        return generate_groq_response(prompt)

    except Exception:

        print("Groq failed.")

    # ==========================
    # Final Fallback
    # ==========================

    return """
The AI services are currently unavailable.

Please try again in a few minutes.
"""