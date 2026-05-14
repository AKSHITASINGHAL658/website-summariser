import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")

def ask_gemini(site_text, history, question):

    chat_history = ""
    for role, msg in history:
        chat_history += f"{role}: {msg}\n"

    prompt = f"""
You are an AI that answers ONLY using website content.

Website:
{site_text}

Chat history:
{chat_history}

User question:
{question}

Rules:
- Use only website content
- If not found say: "Not found in website"
"""

    response = model.generate_content(prompt)
    return response.text