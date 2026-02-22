import streamlit as st
import requests
import os
from dotenv import load_dotenv

# Load API key
load_dotenv()
API_KEY = os.getenv("GOOGLE_API_KEY")

st.title("🚗 AutoSage - Vehicle Expert")

user_input = st.text_input("Ask about any vehicle:")

if st.button("Submit"):
    if not user_input:
        st.warning("Please enter a question.")
    else:
        url = f"https://generativelanguage.googleapis.com/v1/models/gemini-2.5-flash:generateContent?key={API_KEY}"

        headers = {
            "Content-Type": "application/json"
        }

        data = {
            "contents": [
                {
                    "parts": [
                        {"text": user_input}
                    ]
                }
            ]
        }

        response = requests.post(url, headers=headers, json=data)

        if response.status_code == 200:
            result = response.json()
            output_text = result["candidates"][0]["content"]["parts"][0]["text"]
            st.success("Response:")
            st.write(output_text)
        else:
            st.error("Error occurred:")
            st.write(response.text)
