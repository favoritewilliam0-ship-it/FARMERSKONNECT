import streamlit as st
import google.generativeai as genai

# Configure API
genai.configure(api_key="AIzaSyCU2MnDRnbMJUCMonyF-XWBk3oghgISfG4")

# Load model
model = genai.GenerativeModel("gemini-3.5-flash")

# Title
st.title("FarmersKonnect AI Assistant")

# User question
user_question = st.text_input("Ask any question")

if user_question:

    response = model.generate_content(
        f"""
        You are an AI assistant for FarmersKonnect.

        Answer the question clearly and in detail.

        Question:
        {user_question}
        """
    )

    st.write(response.text)