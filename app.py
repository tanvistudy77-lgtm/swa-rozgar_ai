import streamlit as st
import google.generativeai as genai
from gtts import gTTS
import tempfile
import os

st.set_page_config(page_title="Gujarati → Business English", layout="centered")

# ✅ Gemini automatically reads GOOGLE_API_KEY
genai.configure()

model = genai.GenerativeModel("models/gemini-1.0-pro")

st.title("Gujarati → Business English (with Voice)")

guj_text = st.text_area(
    "Enter Gujarati text",
    placeholder="અહીં ગુજરાતી લખો...",
    height=150
)

if st.button("Convert"):
    if not guj_text.strip():
        st.warning("Please enter Gujarati text.")
    else:
        prompt = f"""
Translate the following Gujarati text into professional,
clear business English suitable for global communication.

Gujarati:
{guj_text}
"""
        response = model.generate_content(prompt)
        english_text = response.text

        st.subheader("Business English Output")
        st.write(english_text)

        # 🔊 Text to Speech (English)
        tts = gTTS(text=english_text, lang="en")
        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as f:
            tts.save(f.name)
            st.audio(f.name)
