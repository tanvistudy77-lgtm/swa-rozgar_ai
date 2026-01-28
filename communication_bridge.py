import google.generativeai as genai
import streamlit as st

genai.configure(api_key=st.secrets["GEMINI_API_KEY"])

def client_to_artisan(client_message: str) -> str:
    model = genai.GenerativeModel("gemini-2.5-flash")

    prompt = f"""
You are an AI communication mediator.

Context:
A global buyer writes in English.
A rural Gujarati artisan must understand clearly.

Task:
Convert the buyer's message into SIMPLE Gujarati.
Keep meaning, remove complexity, keep polite tone.

Buyer Message (English):
{client_message}

Output:
Gujarati explanation only.
"""

    response = model.generate_content(prompt)
    return response.text


def artisan_to_client(artisan_message: str) -> str:
    model = genai.GenerativeModel("gemini-2.5-flash")

    prompt = f"""
You are an AI communication mediator.

Context:
A rural Gujarati artisan replies in Gujarati.
A global buyer expects professional English.

Task:
Convert the artisan's message into CLEAR, POLITE business English.

Artisan Message (Gujarati):
{artisan_message}

Output:
Professional English reply only.
"""

    response = model.generate_content(prompt)
    return response.text
