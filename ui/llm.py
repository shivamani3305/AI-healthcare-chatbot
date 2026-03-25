import os
import google.generativeai as genai

genai.configure(api_key="AIzaSyBXnRGajiyW6979wHxsPWAbAGvYqEH1l9E")


from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("AIzaSyBXnRGajiyW6979wHxsPWAbAGvYqEH1l9E"))

model = genai.GenerativeModel("gemini-2.5-flash-lite")

def health_assistant_response(context, user_input, conversation):
    prompt = f"""
You are an AI Health Assistant.

Rules:
- You are NOT a doctor.
- Use ONLY the provided database knowledge.
- If symptoms are insufficient, ask 2–3 follow-up questions.
- If sufficient, identify the MOST LIKELY condition.
- Suggest only BASIC precautions.
- Always include a medical disclaimer.

Conversation so far:
{conversation}

Medical Knowledge (from database):
{context}

User Symptoms:
{user_input}

Response format:

IF symptoms are insufficient:
"To better understand your condition, please answer:
1. ...
2. ...
3. ..."

ELSE:
"Based on the symptoms, the possible condition may be: <condition>

Precautions:
- ...
- ...
- ...

⚠️ Disclaimer: This is not a medical diagnosis. Please consult a healthcare professional."

Answer:
"""
    response = model.generate_content(prompt)
    return response.text.strip()
