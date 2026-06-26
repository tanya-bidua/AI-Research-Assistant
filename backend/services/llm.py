import google.generativeai as genai
from config import GEMINI_API_KEY

genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")


def generate_answer(question, retrieved_chunks):

    context = "\n\n".join(retrieved_chunks)

    prompt = f"""
Context:
{context}

Question:
{question}

Answer:
"""

    try:
        print("=" * 50)
        print("Prompt being sent to Gemini:")
        print(prompt)
        print("=" * 50)

        response = model.generate_content(prompt)

        print("Response object:")
        print(response)

        print("Response.text:")
        print(getattr(response, "text", None))

        return getattr(response, "text", "No text returned")

    except Exception as e:
        print("ERROR:", e)
        return str(e)