import os

from dotenv import load_dotenv
from google import genai


load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=API_KEY)


def generate_response(prompt):

    try:

        response = client.models.generate_content(
            model="gemini-2.5-flash-lite",
            contents=prompt
        )

        return response.text


    except Exception as e:

        print("GEMINI ERROR:", e)

        return """
Demo AI Response:

The delegate supports international cooperation,
sustainable policies, and diplomatic solutions.
Countries must work together to address global challenges.
"""