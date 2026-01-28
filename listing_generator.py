import google.generativeai as genai
import streamlit as st

# Configure Gemini API (loaded from .streamlit/secrets.toml)
genai.configure(api_key=st.secrets["GEMINI_API_KEY"])


def generate_global_listing(user_input: str) -> str:
    """
    Converts Gujarati artisan input into:
    1. Global-ready business English product listing
    2. Simple Gujarati explanation for the artisan
    """

    model = genai.GenerativeModel("gemini-2.5-flash")

    prompt = f"""
You are an AI-powered business communication assistant for rural Indian artisans.

Context:
The artisan provides product details in Gujarati.
They do NOT know English or global selling platforms.

Your job is to act as a communication bridge.

User Input (Gujarati):
{user_input}

TASKS:

PART 1 — Global Output (English):
- Create a professional product title
- Write a clear, premium product description suitable for global buyers
- List key features in bullet points
- Suggest a reasonable price range in USD
- Recommend suitable global platforms (Etsy, Amazon, Instagram, Shopify)

PART 2 — Artisan Explanation (Gujarati):
Explain the above information in VERY SIMPLE Gujarati so that a rural artisan understands:
- What the product description is saying
- Why this price range is suggested
- Where and how they should sell the product

RULES:
- Do NOT do word-to-word translation
- Focus on clarity, business tone, and cultural authenticity
- Keep Gujarati explanation simple and practical

OUTPUT FORMAT (strictly follow):

---
### 🌍 Global Product Listing (English)

### 🏷 Product Title
### 📝 Product Description
### ✨ Key Features
### 💰 Suggested Price (USD)
### 🌐 Best Platforms to Sell

---

### 🧑‍🌾 Artisan Explanation (Gujarati)

---
"""

    response = model.generate_content(prompt)
    return response.text
